from datetime import datetime, timedelta, timezone
import re
from threading import Lock
from time import monotonic
from uuid import UUID
from zoneinfo import ZoneInfo

import httpx
from fastapi import Depends, FastAPI, HTTPException, Query, Request
from pydantic import BaseModel, Field
from sqlalchemy import func, or_, select, exists, event
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, load_only

from .db import get_db
from .fuel_exclusions import EXCLUDED_FUEL_RETAILER_CODES, is_excluded_fuel_brand
from .request_limits import client_address, limit_locality_search, request_limits
from .grocery import GroceryGroup, GroceryIdentity
from .technology import TechnologyIdentity
from .barcodes import gtin_aliases
from .models import (
    AlternativeFuelStation,
    BranchHoursSchedule,
    BranchWeeklyHours,
    BranchHoursException,
    Category,
    Locality,
    Product,
    Retailer,
    StoreBranch,
    RetailerHoursSchedule,
    RetailerWeeklyHours,
    RetailerHoursException,
)
from .marketplace import CurrentPrice, ProductBarcode, Promotion
from .workflows import (
    ReviewSubmission,
    ReceiptJob,
    CollectionSource,
    ProductImage,
    NationalOffer,
    ProductIdentificationRequest,
)

app = FastAPI(title="Спестослав API", version="0.6.0")


class CategoryResponse(BaseModel):
    code: str
    name_bg: str
    name_en: str


class LocalityResponse(BaseModel):
    id: str
    name: str
    name_bg: str | None = None
    name_latin: str | None = None
    # Empty compatibility field for APK 001/002; there is no postal search/storage.
    postal_codes: list[str] = Field(default_factory=list, deprecated=True)
    type: str
    municipality: str | None = None
    region: str | None = None


class AlternativeFuelStationResponse(BaseModel):
    id: str
    station_type: str
    operator_name: str | None = None
    venue_name: str | None = None
    location_description: str | None = None
    address: str | None = None
    power_kw: float | None = None
    connector_details: list[dict] = Field(default_factory=list)
    access_details: str | None = None
    source_url: str | None = None
    match_scope: str
    matched_locality: str
    municipality: str | None = None


def _normalise_place(value: str | None) -> str:
    return " ".join((value or "").casefold().split())


def _locality_aliases(locality: Locality) -> set[str]:
    aliases = {
        _normalise_place(locality.name),
        _normalise_place(locality.name_bg),
        _normalise_place(locality.name_latin),
    }
    aliases.discard("")
    # Preserve the common Sofia/Sofija transliteration accepted by locality search.
    aliases.update(alias.replace("ija", "ia") for alias in tuple(aliases) if "ija" in alias)
    return aliases


def _address_place_names(address: str | None) -> set[str]:
    # Only comma-delimited locality components are considered. Street names
    # and house numbers are deliberately ignored.
    values = set()
    for part in (address or "").split(","):
        value = _normalise_place(re.sub(r"\s+\d{4}$", "", part.strip()))
        if value:
            values.add(value)
    return values


def _station_match_scope(
    station: AlternativeFuelStation,
    locality: Locality,
) -> str | None:
    if station.locality_id == locality.id:
        return "locality"

    raw_data = station.raw_data if isinstance(station.raw_data, dict) else {}
    source_settlements = {
        _normalise_place(raw_data.get(key))
        for key in ("city", "town", "village", "settlement")
        if raw_data.get(key)
    }
    source_municipalities = {
        _normalise_place(raw_data.get("municipality"))
    } - {""}
    address_places = _address_place_names(station.address)

    settlement_aliases = _locality_aliases(locality)
    # Keep common Sofia/Sofija spelling variants, but do not reject duplicated
    # settlement names: each locality remains selectable with its full admin data.
    if source_settlements.intersection(settlement_aliases) or address_places.intersection(settlement_aliases):
        return "settlement"

    municipality = _normalise_place(locality.municipality)
    if municipality and (
        municipality in source_municipalities or municipality in address_places
    ):
        return "municipality"
    return None


# Station-to-locality matching is relatively expensive but changes infrequently.
# Cache the result per database engine; ORM writes invalidate it immediately,
# while the bounded lifetime also picks up changes made by external import jobs.
_STATION_MATCH_CACHE_TTL = 300
_station_match_cache: dict[int, tuple[float, dict[UUID, dict[UUID, str]]]] = {}
_station_match_cache_lock = Lock()


def _invalidate_station_match_cache(_session, _flush_context) -> None:
    changed_models = (Locality, AlternativeFuelStation)
    if any(
        isinstance(row, changed_models)
        for collection in (_session.new, _session.dirty, _session.deleted)
        for row in collection
    ):
        with _station_match_cache_lock:
            _station_match_cache.clear()


event.listen(Session, "after_flush", _invalidate_station_match_cache)


def _station_matches_by_locality(db: Session) -> dict[UUID, dict[UUID, str]]:
    """Return cached station matches, rebuilding only after source data changes."""
    cache_key = id(db.get_bind())
    now = monotonic()
    cached = _station_match_cache.get(cache_key)
    if cached is not None and cached[0] > now:
        return cached[1]

    with _station_match_cache_lock:
        cached = _station_match_cache.get(cache_key)
        now = monotonic()
        if cached is not None and cached[0] > now:
            return cached[1]

        stations = [
            station
            for station in db.scalars(select(AlternativeFuelStation)).all()
            if not is_excluded_fuel_brand(
                station.operator_name, station.venue_name,
                station.source_name, station.source_record_id,
            )
        ]
        if not stations:
            # The common case (including the isolated browser fixture) has no
            # alternative-fuel directory rows. Avoid loading every locality
            # just to build an empty station-match index.
            matches: dict[UUID, dict[UUID, str]] = {}
            _station_match_cache[cache_key] = (
                monotonic() + _STATION_MATCH_CACHE_TTL,
                matches,
            )
            return matches

        localities = db.scalars(select(Locality)).all()
        matches: dict[UUID, dict[UUID, str]] = {}
        for locality in localities:
            locality_matches = {}
            for station in stations:
                scope = _station_match_scope(station, locality)
                if scope is not None:
                    locality_matches[station.id] = scope
            if locality_matches:
                matches[locality.id] = locality_matches

        _station_match_cache[cache_key] = (
            monotonic() + _STATION_MATCH_CACHE_TTL,
            matches,
        )
        return matches

@app.get(
    "/api/v1/alternative-fuel-stations",
    response_model=list[AlternativeFuelStationResponse],
)
def alternative_fuel_stations(locality_id: UUID, db: Session = Depends(get_db)):
    locality = db.get(Locality, locality_id)
    if locality is None:
        raise HTTPException(404, "Locality not found")

    station_matches = _station_matches_by_locality(db).get(locality.id, {})
    if not station_matches:
        return []
    stations = db.scalars(
        select(AlternativeFuelStation)
        .where(AlternativeFuelStation.id.in_(station_matches))
        .order_by(
            AlternativeFuelStation.station_type,
            AlternativeFuelStation.operator_name,
            AlternativeFuelStation.address,
            AlternativeFuelStation.id,
        )
    ).all()
    result = []
    for station in stations:
        scope = station_matches[station.id]
        result.append(AlternativeFuelStationResponse(
            id=str(station.id),
            station_type=station.station_type,
            operator_name=station.operator_name,
            venue_name=station.venue_name,
            location_description=station.location_description,
            address=station.address,
            power_kw=float(station.power_kw) if station.power_kw is not None else None,
            connector_details=[item for item in (station.connector_details or []) if isinstance(item, dict)],
            access_details=station.access_details,
            source_url=station.source_url,
            match_scope=scope,
            matched_locality=locality.name_bg or locality.name,
            municipality=locality.municipality,
        ))
    return result


@app.get("/health")
def health():
    return {"status": "ok", "service": "spestoslav-api"}


@app.get("/ready")
def readiness(db: Session = Depends(get_db)):
    try:
        # Verify the actual API projections, not just TCP connectivity.
        for statement in (
            select(Category).limit(1),
            select(Locality.id, Locality.name_bg, Locality.name_latin).limit(1),
            select(StoreBranch).limit(1),
            select(AlternativeFuelStation.id).limit(1),
            select(BranchHoursSchedule).limit(1),
            select(BranchWeeklyHours).limit(1),
            select(BranchHoursException).limit(1),
            select(Product).limit(1),
            select(CurrentPrice).limit(1),
            select(Promotion).limit(1),
            select(ReviewSubmission.id).limit(1),
            select(
                ReceiptJob.id, ReceiptJob.request_key, ReceiptJob.upload_fingerprint
            ).limit(1),
            select(CollectionSource.code).limit(1),
            select(ProductImage.product_id).limit(1),
            select(NationalOffer.id).limit(1),
            select(ProductIdentificationRequest.id).limit(1),
            select(GroceryGroup.code).limit(1),
            select(GroceryIdentity.product_id).limit(1),
            select(TechnologyIdentity.product_id).limit(1),
        ):
            db.execute(statement)
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=503, detail="Database is not ready") from None
    return {"status": "ready", "service": "spestoslav-api"}


@app.get("/api/v1/categories", response_model=list[CategoryResponse])
def categories(db: Session = Depends(get_db)):
    rows = db.scalars(
        select(Category).where(Category.active.is_(True)).order_by(Category.sort_order)
    ).all()
    return [
        CategoryResponse(code=row.code, name_bg=row.name_bg, name_en=row.name_en)
        for row in rows
    ]


@app.get(
    "/api/v1/localities", response_model=list[LocalityResponse],
    dependencies=[Depends(limit_locality_search)],
)
def search_localities(
    q: str = Query(min_length=2, max_length=80),
    db: Session = Depends(get_db),
):
    term = q.strip()
    if len(term) < 2:
        return []

    normalized = term.casefold()
    # Bulgarian transliterations vary (e.g. София is commonly written Sofia,
    # while GeoNames stores Sofija). Search common "ia" -> "ija" variants too.
    latin_terms = {normalized, normalized.replace("ia", "ija")}
    names_and_terms = (
        (func.lower(Locality.name), latin_terms),
        (func.lower(func.coalesce(Locality.name_latin, "")), latin_terms),
        (func.lower(func.coalesce(Locality.name_bg, "")), {normalized}),
    )
    matches = [(name, value) for name, terms in names_and_terms for value in terms]
    contains = or_(*(name.contains(value, autoescape=True) for name, value in matches))

    # Prefix ranges use the existing lower(name) functional indexes. LIKE with
    # a leading wildcard cannot use those indexes and forced a full scan of the
    # national locality reference table on every ordinary two-character query.
    # SQLite's BINARY text ordering follows Unicode code-point ordering, so the
    # exclusive upper bound safely describes each case-folded prefix range.
    prefix_ranges = []
    exact_matches = []
    for name, value in matches:
        exact_matches.append(name == value)
        if value and ord(value[-1]) < 0x10FFFF:
            upper = value[:-1] + chr(ord(value[-1]) + 1)
            prefix_ranges.append((name >= value) & (name < upper))
    prefix = or_(*prefix_ranges)
    exact = or_(*exact_matches)
    display_name = func.lower(func.coalesce(func.nullif(Locality.name_bg, ""), Locality.name))

    # A locality is selectable only when it has a live branch in a supported
    # category, or an alternative-fuel station explicitly assigned to it.
    branch_vendor = exists(
        select(1)
        .select_from(StoreBranch)
        .join(Retailer, Retailer.code == StoreBranch.retailer_code)
        .join(Category, Category.code == Retailer.category_code)
        .where(
            StoreBranch.locality_id == Locality.id,
            StoreBranch.active.is_(True),
            Retailer.active.is_(True),
            Category.active.is_(True),
            Category.code.in_(("groceries", "technology", "fuel", "FOOD")),
        )
    )
    station_matches = _station_matches_by_locality(db)
    alternative_fuel = Locality.id.in_(set(station_matches))
    eligible = or_(branch_vendor, alternative_fuel)
    base = (
        select(Locality)
        .options(
            load_only(
                Locality.id,
                Locality.name,
                Locality.name_bg,
                Locality.name_latin,
                Locality.type,
                Locality.municipality,
                Locality.region,
            )
        )
        .where(Locality.on_map.is_(True), eligible)
    )
    ordering = (display_name, Locality.name, Locality.id)

    # A complete locality name should resolve directly. This avoids falling
    # through to the expensive substring search for common full-name queries
    # such as Sofia/Sofija while preserving prefix/substring behaviour for
    # partial input.
    localities = db.scalars(base.where(exact).order_by(*ordering).limit(20)).all()
    if not localities:
        # Fetch prefix matches first; the indexed range keeps the common
        # type-ahead path bounded. Only run the substring fallback when fewer
        # than 20 prefix results exist (small fixtures and rare prefixes).
        localities = db.scalars(base.where(prefix).order_by(*ordering).limit(20)).all()
        if len(localities) < 20:
            prefix_ids = [row.id for row in localities]
            remaining = 20 - len(localities)
            fallback = db.scalars(
                base.where(contains)
                .where(Locality.id.not_in(prefix_ids) if prefix_ids else True)
                .order_by(*ordering)
                .limit(remaining)
            ).all()
            localities.extend(fallback)

    return [
        LocalityResponse(
            id=str(locality.id),
            name=locality.name,
            name_bg=locality.name_bg,
            name_latin=locality.name_latin,
            type=locality.type,
            municipality=locality.municipality,
            region=locality.region,
        )
        for locality in localities
    ]


class ProductLookupResponse(BaseModel):
    id: str
    category_code: str
    name: str
    brand: str | None = None
    variant: str | None = None
    package_quantity: float | None = None
    package_unit: str | None = None
    image_url: str | None = None
    barcodes: list[str] = Field(default_factory=list)


class StoreBranchResponse(BaseModel):
    id: str
    retailer_code: str
    retailer_name: str
    category_code: str
    locality_id: str | None
    locality_name: str
    branch_name: str | None = None
    address: str
    source_url: str | None = None


class MerchantBranchResponse(StoreBranchResponse):
    category_code: str
    municipality: str | None
    region: str | None


class MerchantDirectoryResponse(BaseModel):
    branches: list[MerchantBranchResponse]
    next_offset: int | None


def api_timestamp(value):
    if value is not None and value.tzinfo is None:
        return value.replace(tzinfo=timezone.utc)
    return value


class CurrentPriceResponse(BaseModel):
    id: str
    product_id: str
    branch_id: str
    price_eur: float
    source: str
    observed_at: datetime | None = None
    collected_at: datetime | None = None
    verified_at: datetime
    valid_until: datetime | None = None
    expires_at: datetime | None = None


class PromotionResponse(BaseModel):
    id: str
    product_id: str
    branch_id: str
    promotional_price_eur: float
    regular_price_eur: float | None = None
    starts_at: datetime
    ends_at: datetime | None = None


@app.get("/api/v1/products/barcode/{barcode}", response_model=ProductLookupResponse)
def product_by_barcode(barcode: str, db: Session = Depends(get_db)):
    try:
        aliases = gtin_aliases(barcode)
    except ValueError:
        raise HTTPException(422, "Invalid GTIN length or check digit") from None
    products = db.scalars(
        select(Product)
        .join(Category, Category.code == Product.category_code)
        .outerjoin(ProductBarcode, ProductBarcode.product_id == Product.id)
        .where(
            Product.active.is_(True),
            Category.active.is_(True),
            or_(
                Product.barcode.in_(aliases),
                (ProductBarcode.barcode.in_(aliases))
                & ProductBarcode.verified.is_(True),
            ),
        )
        .distinct()
        .limit(2)
    ).all()
    if len(products) > 1:
        raise HTTPException(409, "Barcode identity conflict requires review")
    product = products[0] if products else None
    if product is None:
        raise HTTPException(
            status_code=404, detail="Product not found for this barcode"
        )
    codes = db.scalars(
        select(ProductBarcode.barcode)
        .where(
            ProductBarcode.product_id == product.id, ProductBarcode.verified.is_(True)
        )
        .order_by(ProductBarcode.barcode)
    ).all()
    if product.barcode and product.barcode not in codes:
        codes.append(product.barcode)
    return ProductLookupResponse(
        id=str(product.id),
        category_code=product.category_code,
        name=product.name,
        brand=product.brand,
        variant=product.variant,
        package_quantity=float(product.package_quantity)
        if product.package_quantity is not None
        else None,
        package_unit=product.package_unit,
        barcodes=codes,
        image_url=(
            image.image_url if (image := db.get(ProductImage, product.id)) else None
        ),
    )


class BarcodeReferenceResponse(BaseModel):
    name: str
    brand: str
    quantity: str


def barcode_reference_request():
    return httpx.get


@app.get("/api/v1/products/barcode-reference/{barcode}", response_model=BarcodeReferenceResponse)
def barcode_reference(barcode: str, request: Request, read_reference=Depends(barcode_reference_request)):
    try:
        aliases = gtin_aliases(barcode)
    except ValueError:
        raise HTTPException(422, "Invalid GTIN length or check digit") from None
    # Open Food Facts allows 100 product lookups/minute per IP. Leave capacity
    # for other users of the same egress IP and avoid retrying upstream errors.
    request_limits.check("barcode-reference", 60, (client_address(request), 15), ("upstream", 60))
    code = barcode.lstrip("0").zfill(8 if len(barcode) == 8 else 13)
    # Open Food Facts uses EAN-13 for UPC-A and preserves genuine GTIN-14.
    try:
        response = read_reference(
            f"https://world.openfoodfacts.org/api/v2/product/{code}",
            params={"fields": "code,product_name,product_name_bg,brands,quantity"},
            headers={"User-Agent": "Spestovnik (https://github.com/Per5on/spestoslav)"},
            timeout=5,
        )
        if response.status_code == 404:
            raise HTTPException(404, "Product reference not found")
        response.raise_for_status()
        payload = response.json()
        product = payload.get("product") or {}
        name = product.get("product_name_bg") or product.get("product_name") or ""
        if (payload.get("status") != 1 or product.get("code") not in aliases
                or not isinstance(name, str) or not name.strip()):
            raise HTTPException(404, "Product reference not found")
        brand, quantity = product.get("brands"), product.get("quantity")
        return BarcodeReferenceResponse(
            name=name.strip()[:200],
            brand=brand.strip()[:160] if isinstance(brand, str) else "",
            quantity=quantity.strip()[:80] if isinstance(quantity, str) else "",
        )
    except (httpx.HTTPError, ValueError, TypeError, AttributeError):
        raise HTTPException(503, "Product reference source unavailable") from None


def _branch_matches_locality(branch_locality: Locality):
    aliases = _locality_aliases(branch_locality)
    conditions = [StoreBranch.locality_id == branch_locality.id]
    if aliases:
        for column in (StoreBranch.settlement, StoreBranch.city):
            conditions.append(func.lower(func.trim(column)).in_(aliases))
    if branch_locality.municipality:
        conditions.append(
            func.lower(func.trim(StoreBranch.municipality))
            == branch_locality.municipality.casefold()
        )
    return or_(*conditions)


@app.get("/api/v1/stores", response_model=list[StoreBranchResponse])
def stores_for_locality(
    locality_id: UUID | None = None,
    region: str | None = Query(default=None, max_length=160),
    category_code: str | None = None,
    limit: int = Query(default=100, ge=1, le=500),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
):
    if locality_id is None and not region:
        raise HTTPException(422, "Provide a canonical locality_id or region")
    locality = db.get(Locality, locality_id) if locality_id else None
    if locality_id and locality is None:
        raise HTTPException(404, "Locality not found")
    locality_name = func.coalesce(
        func.nullif(Locality.name_bg, ""),
        func.nullif(Locality.name, ""),
        StoreBranch.settlement,
        StoreBranch.city,
        StoreBranch.municipality,
        StoreBranch.region,
    )
    rows = db.execute(
        select(
            StoreBranch, Retailer.name, Retailer.category_code,
            locality_name, Retailer.website_url,
        )
        .join(Retailer, Retailer.code == StoreBranch.retailer_code)
        .join(Category, Category.code == Retailer.category_code)
        .outerjoin(Locality, Locality.id == StoreBranch.locality_id)
        .where(
            StoreBranch.active.is_(True),
            Retailer.active.is_(True),
            Category.active.is_(True),
            Category.code.in_(("groceries", "technology", "fuel", "FOOD")),
        )
        .where(
            _branch_matches_locality(locality)
            if locality
            else or_(
                func.lower(func.trim(Locality.region)) == region.casefold(),
                func.lower(func.trim(StoreBranch.region)) == region.casefold(),
            )
        )
        .where(Retailer.category_code == category_code if category_code else True)
        .where(
            or_(
                Retailer.category_code != "fuel",
                func.lower(Retailer.code).notin_(EXCLUDED_FUEL_RETAILER_CODES),
            )
        )
        .order_by(Retailer.name, StoreBranch.address, StoreBranch.id)
        .offset(offset)
        .limit(limit)
    ).all()
    return [
        StoreBranchResponse(
            id=str(branch.id),
            retailer_code=branch.retailer_code,
            retailer_name=retailer_name,
            category_code=retailer_category,
            locality_id=str(branch.locality_id) if branch.locality_id else None,
            locality_name=resolved_locality_name or branch.settlement or branch.city or branch.municipality or branch.region or "",
            branch_name=branch.branch_name,
            address=branch.address,
            source_url=source_url,
        )
        for branch, retailer_name, retailer_category, resolved_locality_name, source_url in rows
    ]


@app.get("/api/v1/merchant-directory", response_model=MerchantDirectoryResponse)
def merchant_directory(
    limit: int = Query(default=100, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
):
    locality_name = func.coalesce(
        func.nullif(Locality.name_bg, ""),
        func.nullif(Locality.name, ""),
        StoreBranch.settlement,
        StoreBranch.city,
        StoreBranch.municipality,
        StoreBranch.region,
    )
    rows = db.execute(
        select(
            StoreBranch, Retailer, locality_name,
            func.coalesce(Locality.municipality, StoreBranch.municipality),
            func.coalesce(Locality.region, StoreBranch.region),
        )
        .join(Retailer, Retailer.code == StoreBranch.retailer_code)
        .join(Category, Category.code == Retailer.category_code)
        .outerjoin(Locality, Locality.id == StoreBranch.locality_id)
        .where(StoreBranch.active.is_(True), Retailer.active.is_(True), Category.active.is_(True))
        .where(
            or_(
                Retailer.category_code != "fuel",
                func.lower(Retailer.code).notin_(EXCLUDED_FUEL_RETAILER_CODES),
            )
        )
        .order_by(
            Retailer.category_code, locality_name, Locality.id,
            Retailer.name, StoreBranch.address, StoreBranch.id,
        )
        .offset(offset)
        .limit(limit + 1)
    ).all()
    return MerchantDirectoryResponse(
        branches=[
            MerchantBranchResponse(
                id=str(branch.id),
                retailer_code=retailer.code,
                retailer_name=retailer.name,
                category_code=retailer.category_code,
                locality_id=str(branch.locality_id) if branch.locality_id else None,
                locality_name=name or branch.settlement or branch.city or branch.municipality or branch.region or "",
                municipality=municipality or branch.municipality,
                region=region or branch.region,
                branch_name=branch.branch_name,
                address=branch.address,
                source_url=retailer.website_url,
            )
            for branch, retailer, name, municipality, region in rows[:limit]
        ],
        next_offset=offset + limit if len(rows) > limit else None,
    )


@app.get("/api/v1/working-hours")
def working_hours(
    locality_id: UUID,
    db: Session = Depends(get_db),
):
    """Return published hours for branches matched at settlement/municipality level."""
    locality = db.get(Locality, locality_id)
    if locality is None:
        raise HTTPException(404, "Locality not found")
    branches = db.execute(
        select(StoreBranch, Retailer, Locality)
        .join(Retailer, Retailer.code == StoreBranch.retailer_code)
        .join(Category, Category.code == Retailer.category_code)
        .outerjoin(Locality, Locality.id == StoreBranch.locality_id)
        .where(
            StoreBranch.active.is_(True),
            Retailer.active.is_(True),
            Category.active.is_(True),
            _branch_matches_locality(locality),
            or_(
                Retailer.category_code != "fuel",
                func.lower(Retailer.code).notin_(EXCLUDED_FUEL_RETAILER_CODES),
            ),
            or_(
                Retailer.category_code != "fuel",
                func.lower(Retailer.code).notin_(EXCLUDED_FUEL_RETAILER_CODES),
            ),
        )
        .order_by(Retailer.category_code, Retailer.name, StoreBranch.address, StoreBranch.id)
    ).all()
    if not branches:
        return {"branches": []}

    retailer_codes = list({retailer.code for _, retailer, _ in branches})
    schedules = {
        row.retailer_code: row
        for row in db.scalars(
            select(RetailerHoursSchedule).where(RetailerHoursSchedule.retailer_code.in_(retailer_codes))
        ).all()
    }
    weekly_rows = db.scalars(
        select(RetailerWeeklyHours)
        .where(RetailerWeeklyHours.retailer_code.in_(retailer_codes))
        .order_by(RetailerWeeklyHours.weekday)
    ).all()
    local_today = datetime.now(ZoneInfo("Europe/Sofia")).date()
    exception_rows = db.scalars(
        select(RetailerHoursException)
        .where(
            RetailerHoursException.retailer_code.in_(retailer_codes),
            RetailerHoursException.exception_date >= local_today,
            RetailerHoursException.exception_date <= local_today + timedelta(days=60),
        )
        .order_by(RetailerHoursException.exception_date)
    ).all()
    weekly_by_retailer: dict[str, list[dict]] = {}
    for row in weekly_rows:
        weekly_by_retailer.setdefault(row.retailer_code, []).append({
            "weekday": row.weekday,
            "is_closed": row.is_closed,
            "opens_at": row.opens_at.strftime("%H:%M") if row.opens_at else None,
            "closes_at": row.closes_at.strftime("%H:%M") if row.closes_at else None,
        })
    exceptions_by_retailer: dict[str, list[dict]] = {}
    for row in exception_rows:
        exceptions_by_retailer.setdefault(row.retailer_code, []).append({
            "date": row.exception_date.isoformat(),
            "label": row.label,
            "is_closed": row.is_closed,
            "opens_at": row.opens_at.strftime("%H:%M") if row.opens_at else None,
            "closes_at": row.closes_at.strftime("%H:%M") if row.closes_at else None,
            "source_url": row.source_url,
        })

    now = datetime.now(timezone.utc)
    result = []
    for branch, retailer, locality in branches:
        schedule = schedules.get(retailer.code)
        status = schedule.status if schedule else "NOT_PUBLISHED"
        if schedule and schedule.checked_at <= now - timedelta(days=30):
            status = "STALE"
        result.append({
            "id": str(branch.id),
            "retailer_name": retailer.name,
            "category_code": retailer.category_code,
            "locality_name": (
                locality.name_bg or locality.name
                if locality
                else branch.settlement or branch.city or branch.municipality or branch.region or ""
            ),
            "branch_name": branch.branch_name,
            "address": branch.address,
            "status": status,
            "checked_at": schedule.checked_at.isoformat() if schedule else None,
            "source_url": schedule.source_url if schedule else None,
            "weekly": weekly_by_retailer.get(retailer.code, []),
            "exceptions": exceptions_by_retailer.get(retailer.code, []),
        })
    return {"branches": result}


@app.get("/api/v1/prices/current", response_model=list[CurrentPriceResponse])
def current_prices(
    product_id: UUID | None = None,
    branch_id: UUID | None = None,
    locality_id: UUID | None = None,
    category_code: str | None = None,
    limit: int = Query(default=500, ge=1, le=500),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
):
    stmt = (
        select(CurrentPrice)
        .join(StoreBranch, StoreBranch.id == CurrentPrice.branch_id)
        .join(Retailer, Retailer.code == StoreBranch.retailer_code)
        .join(Product, Product.id == CurrentPrice.product_id)
        .join(Category, Category.code == Product.category_code)
        .where(
            StoreBranch.active.is_(True),
            Retailer.active.is_(True),
            Product.active.is_(True),
            Category.active.is_(True),
            or_(
                Retailer.category_code != "fuel",
                func.lower(Retailer.code).notin_(EXCLUDED_FUEL_RETAILER_CODES),
            ),
        )
    )
    if product_id:
        stmt = stmt.where(CurrentPrice.product_id == product_id)
    if branch_id:
        stmt = stmt.where(CurrentPrice.branch_id == branch_id)
    if locality_id:
        stmt = stmt.where(StoreBranch.locality_id == locality_id)
    if category_code:
        stmt = stmt.where(Product.category_code == category_code)
    now = datetime.now(timezone.utc)
    rows = db.scalars(
        stmt.where(
            CurrentPrice.verified_at <= now,
            or_(CurrentPrice.expires_at.is_(None), CurrentPrice.expires_at > now),
        )
        .order_by(
            func.coalesce(
                CurrentPrice.observed_at,
                CurrentPrice.collected_at,
            ).desc().nullslast(),
            CurrentPrice.id,
        )
        .offset(offset)
        .limit(limit)
    ).all()
    return [
        CurrentPriceResponse(
            id=str(row.id),
            product_id=str(row.product_id),
            branch_id=str(row.branch_id),
            price_eur=float(row.price_eur),
            source=row.source,
            observed_at=api_timestamp(row.observed_at),
            collected_at=api_timestamp(row.collected_at),
            verified_at=api_timestamp(row.verified_at),
            valid_until=api_timestamp(row.expires_at),
            expires_at=api_timestamp(row.expires_at),
        )
        for row in rows
    ]


@app.get("/api/v1/fuel-snapshot")
def fuel_snapshot(locality_id: UUID, db: Session = Depends(get_db)):
    """Provide the selected locality's fuel view in one client round trip."""
    from .catalog_api import national_offers
    from .write_api import browse_products

    def collect(read, size: int, **filters):
        rows = []
        for offset in range(0, 10000, size):
            page = read(category_code="fuel", db=db, limit=size, offset=offset, **filters)
            rows.extend(page)
            if len(page) < size:
                return rows
        raise HTTPException(503, "Fuel snapshot capacity exceeded")

    return {
        "schema_version": 1,
        "locality_id": str(locality_id),
        "products": collect(browse_products, 100, q=""),
        "stores": collect(stores_for_locality, 500, locality_id=locality_id),
        "prices": collect(current_prices, 500, locality_id=locality_id),
        "online": collect(national_offers, 100, locality_id=locality_id),
    }


@app.get("/api/v1/promotions", response_model=list[PromotionResponse])
def active_promotions(
    locality_id: UUID | None = None,
    branch_id: UUID | None = None,
    product_id: UUID | None = None,
    limit: int = Query(default=500, ge=1, le=500),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
):
    now = datetime.now(timezone.utc)
    stmt = (
        select(Promotion)
        .join(StoreBranch, StoreBranch.id == Promotion.branch_id)
        .join(Retailer, Retailer.code == StoreBranch.retailer_code)
        .join(Product, Product.id == Promotion.product_id)
        .join(Category, Category.code == Product.category_code)
    ).where(
        Retailer.active.is_(True),
        Product.active.is_(True),
        Category.active.is_(True),
        Promotion.verified.is_(True),
        Promotion.starts_at <= now,
        or_(Promotion.ends_at.is_(None), Promotion.ends_at >= now),
        StoreBranch.active.is_(True),
    )
    if locality_id:
        stmt = stmt.where(StoreBranch.locality_id == locality_id)
    if branch_id:
        stmt = stmt.where(Promotion.branch_id == branch_id)
    if product_id:
        stmt = stmt.where(Promotion.product_id == product_id)
    rows = db.scalars(
        stmt.order_by(Promotion.ends_at.asc().nullslast(), Promotion.id)
        .offset(offset)
        .limit(limit)
    ).all()
    return [
        PromotionResponse(
            id=str(row.id),
            product_id=str(row.product_id),
            branch_id=str(row.branch_id),
            promotional_price_eur=float(row.promotional_price_eur),
            regular_price_eur=float(row.regular_price_eur)
            if row.regular_price_eur is not None
            else None,
            starts_at=row.starts_at,
            ends_at=row.ends_at,
        )
        for row in rows
    ]


@app.get("/api/v1/grocery/groups")
def grocery_groups(db: Session = Depends(get_db)):
    rows = db.execute(
        select(GroceryGroup, func.count(GroceryIdentity.product_id))
        .outerjoin(GroceryIdentity, GroceryIdentity.group_code == GroceryGroup.code)
        .group_by(GroceryGroup.code)
        .order_by(GroceryGroup.sort_order, GroceryGroup.code)
    ).all()
    return [
        {"code": g.code, "name_bg": g.name_bg, "name_en": g.name_en, "count": count}
        for g, count in rows
    ]


def include_routers(application):
    from .write_api import router as write_router
    from .receipts import router as receipt_router
    from .catalog_api import router as catalog_router
    from .demo_api import router as demo_router
    from .worker_api import router as worker_router
    from .mobile_auth import router as mobile_auth_router
    from .feedback import router as feedback_router
    from .account import router as account_router
    from .thumbnails import router as thumbnail_router
    from .limits import ReceiptUploadLimit

    for router in (
        write_router,
        receipt_router,
        catalog_router,
        demo_router,
        worker_router,
        mobile_auth_router,
        feedback_router,
        account_router,
        thumbnail_router,
    ):
        application.include_router(router)
    application.add_middleware(ReceiptUploadLimit)


include_routers(app)


@app.middleware("http")
async def private_response_headers(request, call_next):
    response = await call_next(request)
    if request.url.path.startswith(
        ("/api/v1/auth/", "/api/v1/receipts", "/api/v1/account")
    ):
        response.headers["Cache-Control"] = "no-store"
        response.headers["Pragma"] = "no-cache"
    return response
