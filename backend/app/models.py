import uuid
from datetime import date, datetime, time
from decimal import Decimal
from sqlalchemy import (
    Boolean,
    JSON,
    CheckConstraint,
    CHAR,
    Date,
    DateTime,
    Index,
    ForeignKey,
    Float,
    Integer,
    Numeric,
    SmallInteger,
    String,
    Text,
    Time,
    UniqueConstraint,
    text,
    func,
)
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column
from .db import Base


class Category(Base):
    __tablename__ = "product_categories"
    code: Mapped[str] = mapped_column(String(40), primary_key=True)
    name_bg: Mapped[str] = mapped_column(String(120), nullable=False)
    name_en: Mapped[str] = mapped_column(String(120), nullable=False)
    description_bg: Mapped[str] = mapped_column(String(300), nullable=False, default="")
    description_en: Mapped[str] = mapped_column(String(300), nullable=False, default="")
    sort_order: Mapped[int] = mapped_column(nullable=False, default=0)
    active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True, server_default=text("true"))


class Locality(Base):
    __tablename__ = "inhabited_localities"
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, server_default=func.gen_random_uuid()
    )
    source: Mapped[str] = mapped_column(String(40), nullable=False)
    source_id: Mapped[str] = mapped_column(String(100), nullable=False)
    name: Mapped[str] = mapped_column(String(180), nullable=False)
    name_bg: Mapped[str | None] = mapped_column(String(180))
    name_latin: Mapped[str | None] = mapped_column(String(180))
    municipality_code: Mapped[str | None] = mapped_column(String(20))
    region_code: Mapped[str | None] = mapped_column(String(12))
    latitude: Mapped[float | None] = mapped_column(Float)
    longitude: Mapped[float | None] = mapped_column(Float)
    type: Mapped[str] = mapped_column(String(24), nullable=False, default="OTHER", server_default=text("'OTHER'"))
    municipality: Mapped[str | None] = mapped_column(String(160))
    region: Mapped[str | None] = mapped_column(String(160))
    on_map: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True, server_default=text("true"))
    __table_args__ = (
        UniqueConstraint("source", "source_id", name="uq_inhabited_locality_source"),
        Index("idx_inhabited_localities_name", func.lower(name)),
        Index("idx_inhabited_localities_name_bg", func.lower(name_bg)),
        Index("ix_localities_name_latin", func.lower(name_latin)),
        Index("idx_inhabited_localities_type", "type"),
        Index("idx_inhabited_localities_on_map", "on_map"),
        CheckConstraint("latitude >= -90 AND latitude <= 90", name="inhabited_localities_latitude_check"),
        CheckConstraint("longitude >= -180 AND longitude <= 180", name="inhabited_localities_longitude_check"),
        CheckConstraint("type IN ('CITY', 'TOWN', 'VILLAGE', 'OTHER')", name="inhabited_localities_type_check"),
    )


class LocalityEkatte(Base):
    __tablename__ = "locality_ekatte"
    locality_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("inhabited_localities.id"), primary_key=True
    )
    ekatte_code: Mapped[str] = mapped_column(String(5), nullable=False)
    source_reference: Mapped[str] = mapped_column(String(500), nullable=False)
    source_as_of: Mapped[date] = mapped_column(Date, nullable=False)
    __table_args__ = (
        UniqueConstraint("ekatte_code", name="uq_locality_ekatte_code"),
        CheckConstraint("length(ekatte_code) = 5", name="ck_locality_ekatte_length"),
    )


class KolkostruvaCategory(Base):
    """Basket category number used by kolkostruva.bg, with the app's category label."""

    __tablename__ = "kolkostruva_categories"
    category_code: Mapped[int] = mapped_column(SmallInteger, primary_key=True)
    label: Mapped[str] = mapped_column(String(300), nullable=False)
    __table_args__ = (
        UniqueConstraint("label", name="uq_kolkostruva_category_label"),
        CheckConstraint("category_code > 0", name="ck_kolkostruva_category_positive"),
    )


class CategoryPriceObservation(Base):
    """Lowest shelf and promo price of one retailer/place/category snapshot.

    observed_on is the source snapshot date; collected_at is when this app
    imported it. They must not be substituted for one another.
    """

    __tablename__ = "category_price_observations"
    retailer_code: Mapped[str] = mapped_column(
        ForeignKey("catalog_retailers.code"), primary_key=True
    )
    ekatte_code: Mapped[str] = mapped_column(String(5), primary_key=True)
    category_code: Mapped[int] = mapped_column(
        ForeignKey("kolkostruva_categories.category_code"), primary_key=True
    )
    price_eur: Mapped[Decimal] = mapped_column(Numeric(12, 4), nullable=False)
    promo_price_eur: Mapped[Decimal | None] = mapped_column(Numeric(12, 4))
    item_count: Mapped[int] = mapped_column(Integer, nullable=False)
    observed_on: Mapped[date] = mapped_column(Date, nullable=False)
    collected_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    source: Mapped[str] = mapped_column(
        String(80), nullable=False, default="kolkostruva.bg", server_default="kolkostruva.bg"
    )
    __table_args__ = (
        CheckConstraint("price_eur > 0", name="ck_category_price_positive"),
        CheckConstraint(
            "promo_price_eur IS NULL OR promo_price_eur > 0", name="ck_category_promo_positive"
        ),
        CheckConstraint("item_count > 0", name="ck_category_items_positive"),
        CheckConstraint("length(ekatte_code) = 5", name="ck_category_ekatte_length"),
        Index("category_price_by_place", "ekatte_code", "observed_on"),
    )


class Retailer(Base):
    __tablename__ = "catalog_retailers"
    code: Mapped[str] = mapped_column(String(64), primary_key=True)
    name: Mapped[str] = mapped_column(String(160), nullable=False)
    category_code: Mapped[str] = mapped_column(
        ForeignKey("product_categories.code"), nullable=False
    )
    website_url: Mapped[str | None] = mapped_column(String(500))
    active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True, server_default=text("true"))
    __table_args__ = (Index("idx_catalog_retailers_category", "category_code", "active"),)


class Product(Base):
    __tablename__ = "products"
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, server_default=func.gen_random_uuid()
    )
    category_code: Mapped[str] = mapped_column(
        ForeignKey("product_categories.code"), nullable=False
    )
    barcode: Mapped[str | None] = mapped_column(String(64), index=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    brand: Mapped[str | None] = mapped_column(String(160))
    name: Mapped[str] = mapped_column(String(240), nullable=False)
    variant: Mapped[str | None] = mapped_column(String(240))
    package_quantity: Mapped[Decimal | None] = mapped_column(Numeric(12, 3))
    package_unit: Mapped[str | None] = mapped_column(String(32))
    normalized_name: Mapped[str] = mapped_column(String(320), nullable=False)
    active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True, server_default=text("true"))
    __table_args__ = (
        CheckConstraint("package_quantity IS NULL OR package_quantity > 0", name="products_package_quantity_check"),
        Index("uq_products_barcode", "barcode", unique=True, postgresql_where=text("barcode IS NOT NULL AND barcode <> ''")),
        Index("idx_products_category_name", "category_code", text("lower(name)")),
        Index("idx_products_normalized_name", text("lower(normalized_name)")),
    )


class StoreBranch(Base):
    __tablename__ = "store_branches"
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, server_default=func.gen_random_uuid()
    )
    retailer_code: Mapped[str] = mapped_column(
        ForeignKey("catalog_retailers.code"), nullable=False
    )
    locality_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("inhabited_localities.id")
    )
    retailer_name: Mapped[str | None] = mapped_column(String(160))
    city: Mapped[str | None] = mapped_column(String(120))
    settlement: Mapped[str | None] = mapped_column(String(160))
    locality_type: Mapped[str] = mapped_column(String(24), nullable=False, server_default="OTHER")
    municipality: Mapped[str | None] = mapped_column(String(120))
    region: Mapped[str | None] = mapped_column(String(120))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    last_seen_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    branch_name: Mapped[str | None] = mapped_column(String(160))
    address: Mapped[str] = mapped_column(String(300), nullable=False)
    latitude: Mapped[float | None] = mapped_column(Float)
    longitude: Mapped[float | None] = mapped_column(Float)
    source: Mapped[str] = mapped_column(String(40), nullable=False, default="MANUAL", server_default=text("'MANUAL'"))
    source_id: Mapped[str | None] = mapped_column(String(100))
    active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True, server_default=text("true"))
    __table_args__ = (
        Index("ix_store_branches_locality_active", "locality_id", "active"),
        Index("idx_store_branches_city_active", text("lower(city)"), "active"),
        Index("idx_store_branches_settlement_active", text("lower(settlement)"), "active"),
        Index("idx_store_branches_retailer", "retailer_code"),
        Index("idx_store_branches_active", "active"),
        Index("uq_store_branches_source_id", "source", "source_id", unique=True),
        CheckConstraint("latitude IS NULL OR (latitude >= -90 AND latitude <= 90)", name="store_branches_latitude_check"),
        CheckConstraint("longitude IS NULL OR (longitude >= -180 AND longitude <= 180)", name="store_branches_longitude_check"),
        CheckConstraint("locality_type IN ('CITY', 'TOWN', 'VILLAGE', 'OTHER')", name="store_branches_locality_type_check"),
    )


class AlternativeFuelStation(Base):
    """CNG and EV locations imported from external station directories."""

    __tablename__ = "alternative_fuel_stations"
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4,
        server_default=func.gen_random_uuid(),
    )
    station_type: Mapped[str] = mapped_column(String, nullable=False)
    operator_name: Mapped[str | None] = mapped_column(String)
    venue_name: Mapped[str | None] = mapped_column(String)
    location_description: Mapped[str | None] = mapped_column(String)
    address: Mapped[str | None] = mapped_column(String)
    locality_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("inhabited_localities.id", ondelete="SET NULL")
    )
    latitude: Mapped[float | None] = mapped_column(Float)
    longitude: Mapped[float | None] = mapped_column(Float)
    power_kw: Mapped[Decimal | None] = mapped_column(Numeric)
    connector_details: Mapped[list] = mapped_column(
        JSON().with_variant(JSONB(), "postgresql"), nullable=False,
        default=list, server_default=text("'[]'"),
    )
    access_details: Mapped[str | None] = mapped_column(Text)
    source_name: Mapped[str] = mapped_column(String, nullable=False)
    source_record_id: Mapped[str | None] = mapped_column(String)
    source_url: Mapped[str | None] = mapped_column(Text)
    dedup_key: Mapped[str] = mapped_column(String, nullable=False)
    source_updated_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    imported_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )
    raw_data: Mapped[dict] = mapped_column(
        JSON().with_variant(JSONB(), "postgresql"), nullable=False,
        default=dict, server_default=text("'{}'"),
    )
    __table_args__ = (
        CheckConstraint(
            "station_type IN ('EV', 'CNG')",
            name="alternative_fuel_stations_station_type_check",
        ),
        CheckConstraint(
            "latitude IS NULL OR (latitude >= -90 AND latitude <= 90)",
            name="alternative_fuel_stations_latitude_check",
        ),
        CheckConstraint(
            "longitude IS NULL OR (longitude >= -180 AND longitude <= 180)",
            name="alternative_fuel_stations_longitude_check",
        ),
        Index(
            "uq_alt_fuel_station_source", "source_name", "source_record_id",
            unique=True,
        ),
        Index(
            "uq_alt_fuel_station_dedup", "station_type", "dedup_key",
            unique=True,
        ),
        Index("ix_alt_fuel_station_locality_type", "locality_id", "station_type"),
        Index("ix_alt_fuel_station_operator", "operator_name"),
        Index("ix_alt_fuel_station_coords", "latitude", "longitude"),
    )


class BranchHoursSchedule(Base):
    __tablename__ = "branch_hours_schedules"
    branch_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("store_branches.id", ondelete="CASCADE"), primary_key=True
    )
    status: Mapped[str] = mapped_column(String(24), nullable=False, default="VERIFIED", server_default=text("'VERIFIED'"))
    source_url: Mapped[str] = mapped_column(String(1000), nullable=False)
    checked_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    effective_from: Mapped[date | None] = mapped_column(Date)
    parser_id: Mapped[str] = mapped_column(String(100), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now()
    )


    __table_args__ = (
        CheckConstraint("status IN ('VERIFIED', 'STALE', 'UNAVAILABLE', 'NOT_PUBLISHED')", name="branch_hours_schedules_status_check"),
    )

class BranchWeeklyHours(Base):
    __tablename__ = "branch_weekly_hours"
    branch_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("branch_hours_schedules.branch_id", ondelete="CASCADE"), primary_key=True
    )
    weekday: Mapped[int] = mapped_column(SmallInteger, primary_key=True)
    is_closed: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False, server_default=text("false"))
    opens_at: Mapped[time | None] = mapped_column(Time)
    closes_at: Mapped[time | None] = mapped_column(Time)
    __table_args__ = (
        CheckConstraint("weekday BETWEEN 0 AND 6", name="branch_weekly_hours_weekday_check"),
        CheckConstraint("(is_closed AND opens_at IS NULL AND closes_at IS NULL) OR (NOT is_closed AND opens_at IS NOT NULL AND closes_at IS NOT NULL)", name="branch_weekly_hours_check"),
    )


class BranchHoursException(Base):
    __tablename__ = "branch_hours_exceptions"
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    branch_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("branch_hours_schedules.branch_id", ondelete="CASCADE"), nullable=False
    )
    exception_date: Mapped[date] = mapped_column(Date, nullable=False)
    label: Mapped[str] = mapped_column(String(160), nullable=False)
    is_closed: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False, server_default=text("false"))
    opens_at: Mapped[time | None] = mapped_column(Time)
    closes_at: Mapped[time | None] = mapped_column(Time)
    source_url: Mapped[str] = mapped_column(String(1000), nullable=False)
    __table_args__ = (
        CheckConstraint("(is_closed AND opens_at IS NULL AND closes_at IS NULL) OR (NOT is_closed AND opens_at IS NOT NULL AND closes_at IS NOT NULL)", name="branch_hours_exceptions_check"),
        UniqueConstraint("branch_id", "exception_date", name="uq_branch_hours_exception_date"),
        Index("ix_branch_hours_exceptions_date", "exception_date"),
    )


class RetailerHoursSchedule(Base):
    __tablename__ = "retailer_hours_schedules"
    retailer_code: Mapped[str] = mapped_column(
        ForeignKey("catalog_retailers.code", ondelete="CASCADE"), primary_key=True
    )
    status: Mapped[str] = mapped_column(String(24), nullable=False, default="VERIFIED", server_default=text("'VERIFIED'"))
    source_url: Mapped[str] = mapped_column(String(1000), nullable=False)
    checked_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    effective_from: Mapped[date | None] = mapped_column(Date)
    parser_id: Mapped[str] = mapped_column(String(100), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now())
    __table_args__ = (
        CheckConstraint("status IN ('VERIFIED', 'STALE', 'UNAVAILABLE', 'NOT_PUBLISHED')", name="retailer_hours_schedules_status_check"),
    )


class RetailerWeeklyHours(Base):
    __tablename__ = "retailer_weekly_hours"
    retailer_code: Mapped[str] = mapped_column(
        ForeignKey("retailer_hours_schedules.retailer_code", ondelete="CASCADE"), primary_key=True
    )
    weekday: Mapped[int] = mapped_column(SmallInteger, primary_key=True)
    is_closed: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False, server_default=text("false"))
    opens_at: Mapped[time | None] = mapped_column(Time)
    closes_at: Mapped[time | None] = mapped_column(Time)
    __table_args__ = (
        CheckConstraint("weekday BETWEEN 0 AND 6", name="retailer_weekly_hours_weekday_check"),
        CheckConstraint("(is_closed AND opens_at IS NULL AND closes_at IS NULL) OR (NOT is_closed AND opens_at IS NOT NULL AND closes_at IS NOT NULL)", name="retailer_weekly_hours_check"),
    )


class RetailerHoursException(Base):
    __tablename__ = "retailer_hours_exceptions"
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    retailer_code: Mapped[str] = mapped_column(
        ForeignKey("retailer_hours_schedules.retailer_code", ondelete="CASCADE"), nullable=False
    )
    exception_date: Mapped[date] = mapped_column(Date, nullable=False)
    label: Mapped[str] = mapped_column(String(160), nullable=False)
    is_closed: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False, server_default=text("false"))
    opens_at: Mapped[time | None] = mapped_column(Time)
    closes_at: Mapped[time | None] = mapped_column(Time)
    source_url: Mapped[str] = mapped_column(String(1000), nullable=False)
    __table_args__ = (
        CheckConstraint("(is_closed AND opens_at IS NULL AND closes_at IS NULL) OR (NOT is_closed AND opens_at IS NOT NULL AND closes_at IS NOT NULL)", name="retailer_hours_exceptions_check"),
        UniqueConstraint("retailer_code", "exception_date", name="uq_retailer_hours_exception_date"),
        Index("ix_retailer_hours_exceptions_date", "exception_date"),
    )


class PriceObservation(Base):
    __tablename__ = "price_observations"
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, server_default=func.gen_random_uuid()
    )
    product_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("products.id"), nullable=False
    )
    branch_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("store_branches.id"), nullable=False
    )
    price_eur: Mapped[Decimal] = mapped_column(Numeric(12, 4), nullable=False)
    regular_price_eur: Mapped[Decimal | None] = mapped_column(Numeric(12, 4))
    currency: Mapped[str] = mapped_column(CHAR(3), nullable=False, default="EUR", server_default="EUR")
    source: Mapped[str] = mapped_column(String(40), nullable=False)
    source_reference: Mapped[str | None] = mapped_column(String(500))
    verified: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False, server_default=text("false"))
    valid_from: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    valid_until: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    price_note: Mapped[str | None] = mapped_column(String(240))
    legacy_price_timestamp: Mapped[datetime] = mapped_column(
        "legacy_price_timestamp", DateTime(timezone=True), nullable=False,
        server_default=func.now(),
    )
    observed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    collected_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    verified_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    __table_args__ = (
        CheckConstraint("price_eur > 0", name="price_observations_price_eur_check"),
        CheckConstraint("regular_price_eur IS NULL OR regular_price_eur > 0", name="price_observations_regular_price_eur_check"),
        CheckConstraint("currency = 'EUR'", name="price_observations_currency_check"),
        CheckConstraint("valid_until IS NULL OR valid_from IS NULL OR valid_until > valid_from", name="price_observations_check"),
        Index("idx_price_observations_product_branch_time", "product_id", "branch_id", text("collected_at DESC")),
        Index("idx_price_observations_verified_time", "verified", text("collected_at DESC")),
        Index("idx_price_observations_validity", "valid_until"),
    )


class UserSubmission(Base):
    __tablename__ = "user_submissions"
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, server_default=func.gen_random_uuid()
    )
    submission_type: Mapped[str] = mapped_column(String(24), nullable=False)
    content: Mapped[str] = mapped_column(String(4000), nullable=False)
    location_label: Mapped[str | None] = mapped_column(String(180))
    latitude: Mapped[float | None] = mapped_column(Float)
    longitude: Mapped[float | None] = mapped_column(Float)
    status: Mapped[str] = mapped_column(String(16), nullable=False, default="PENDING", server_default=text("'PENDING'"))
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    reviewed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    __table_args__ = (
        CheckConstraint("(latitude IS NULL) = (longitude IS NULL)", name="user_submissions_check"),
        CheckConstraint("length(trim(content)) BETWEEN 1 AND 4000", name="user_submissions_content_check"),
        CheckConstraint("latitude IS NULL OR (latitude >= -90 AND latitude <= 90)", name="user_submissions_latitude_check"),
        CheckConstraint("longitude IS NULL OR (longitude >= -180 AND longitude <= 180)", name="user_submissions_longitude_check"),
        CheckConstraint("status IN ('PENDING', 'APPROVED', 'REJECTED')", name="user_submissions_status_check"),
        CheckConstraint("submission_type IN ('SUGGESTION', 'NOTE', 'OPINION')", name="user_submissions_submission_type_check"),
        Index("idx_user_submissions_status_created", "status", created_at.desc()),
    )

