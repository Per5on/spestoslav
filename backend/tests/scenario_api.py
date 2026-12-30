"""Local mock-simulation server. NEVER imported by the deployed application.

Run: SP...=local-only PYTHONPATH=backend:backend/tests python -m uvicorn scenario_api:app --host 127.0.0.1 --port 8774
"""

import os

if os.getenv("SPESTOVNIK_SIMULATION") != "local-only":
    raise RuntimeError("Explicit local simulation opt-in required")
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from pathlib import Path
import importlib.util
import httpx
from fastapi import Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select, update
import test_locality_search as fixtures
from app.main import app, barcode_reference_request
from app.db import get_db
from app.grocery import GroceryIdentity
from app.auth import current_user, Principal
from app.models import Category, Product, Retailer, StoreBranch
from app.marketplace import CurrentPrice, ProductBarcode, Promotion
from app.workflows import NationalOffer
from app import mobile_auth
from app.receipt_worker import process_one

fixtures.setup_function()
app.dependency_overrides[get_db] = fixtures.override_get_db


def barcode_reference_fixture(url, **_options):
    request = httpx.Request("GET", url)
    if url.endswith("/3017620422003"):
        return httpx.Response(200, request=request, json={
            "status": 1, "product": {"code": "3017620422003", "product_name": "Nutella",
                                     "brands": "Ferrero", "quantity": "400 g"},
        })
    return httpx.Response(404, request=request)


app.dependency_overrides[barcode_reference_request] = lambda: barcode_reference_fixture
root = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location(
    "grocery_import", root / "scripts/import_grocery_catalog.py"
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
with fixtures.TestingSessionLocal.begin() as db:
    module.import_catalog(db, module.load_catalog())
    db.execute(update(Category).where(Category.code == "FOOD").values(active=False))
    db.execute(
        update(Product)
        .where(Product.category_code == "FOOD")
        .values(
            category_code="groceries",
            name="SIM Мляко 1 L",
            normalized_name="sim мляко 1 l",
            barcode="4006381333931",
        )
    )
    db.execute(
        update(Retailer)
        .where(Retailer.code == "TEST")
        .values(category_code="groceries", name="Симулация A")
    )
    db.execute(update(ProductBarcode).values(barcode="4006381333931"))
    db.execute(
        update(Promotion).values(ends_at=datetime.now(timezone.utc) - timedelta(days=1))
    )
    branch = db.scalar(select(StoreBranch))
    branch.address = "Тестова улица A"
    oil = Product(
        category_code="groceries",
        name="SIM Олио 1 L",
        normalized_name="sim олио 1 l",
        barcode="96385074",
    )
    db.add(oil)
    bread = Product(
        category_code="groceries",
        name="SIM Хляб 500 g",
        normalized_name="sim хляб 500 g",
    )
    rice = Product(
        category_code="groceries",
        name="SIM Ориз 1 kg",
        normalized_name="sim ориз 1 kg",
    )
    db.add_all([bread, rice])
    db.flush()
    db.add(
        CurrentPrice(
            product_id=oil.id,
            branch_id=branch.id,
            price_eur=Decimal("3"),
            source="SIMULATION",
            verified_at=datetime.now(timezone.utc),
        )
    )
    product = db.scalar(select(Product).where(Product.barcode == "4006381333931"))
    # Synthetic products must satisfy the same catalogue identity join as
    # source-backed grocery products. Keep their provenance explicitly local-only.
    simulation_products = [
        # Empty source_category is intentional for local-only fixtures:
        # it prevents the production grocery-family classifier from replacing
        # the explicit synthetic product labels in browser workflow assertions.
        (product, "dairy-eggs", "SIM-MILK-1L", ""),
        (oil, "pantry", "SIM-OIL-1L", ""),
        (bread, "bakery-breakfast", "SIM-BREAD-500G", ""),
        (rice, "pantry", "SIM-RICE-1KG", ""),
    ]
    for item, group_code, source_code, source_category in simulation_products:
        db.add(GroceryIdentity(
            product_id=item.id,
            group_code=group_code,
            source="LOCAL_SIMULATION",
            source_product_code=source_code,
            source_category=source_category,
            source_url="https://example.invalid/local-simulation-fixture",
            observed_at=datetime.now(timezone.utc),
        ))
    for code, name, milk_price, oil_price in [
        ("SIM_B", "Симулация B", "1.10", "4"),
        ("SIM_C", "Симулация C", ".50", None),
    ]:
        retailer = Retailer(code=code, name=name, category_code="groceries")
        db.add(retailer)
        db.flush()
        other = StoreBranch(
            retailer_code=code,
            locality_id=branch.locality_id,
            address="Тестова улица " + code,
        )
        db.add(other)
        db.flush()
        for p, v in [(product, milk_price), (oil, oil_price)]:
            if v:
                db.add(
                    CurrentPrice(
                        product_id=p.id,
                        branch_id=other.id,
                        price_eur=Decimal(v),
                        source="SIMULATION",
                        verified_at=datetime.now(timezone.utc),
                    )
                )

    # Published vendor prices deliberately differ from the branch data.
    db.add(Retailer(code="SIM_AWAY", name="Симулация извън града", category_code="groceries"))
    # A second local branch must not create a second quote for the same retailer.
    db.add(StoreBranch(retailer_code="TEST", locality_id=branch.locality_id, address="Тестова улица A2"))
    db.flush()
    now = datetime.now(timezone.utc)
    for code, milk_price, oil_price in [
        ("TEST", "1.25", "3"), ("SIM_B", "1.20", "4"), ("SIM_C", ".50", None),
        ("SIM_AWAY", ".10", ".10"),
    ]:
        for item, price in [(product, milk_price), (oil, oil_price)]:
            if price is not None:
                db.add(NationalOffer(
                    product_id=item.id, retailer_code=code, price_eur=Decimal(price),
                    source_reference="https://supplier.example.invalid/fixture",
                    observed_at=now, verified_at=now, verified_by="simulation",
                    valid_until=now + timedelta(days=1),
                ))

    db.add(Retailer(code="SIM_LIDL", name="Симулация Lidl", category_code="groceries"))
    db.flush()
    db.add(StoreBranch(retailer_code="SIM_LIDL", locality_id=branch.locality_id, address="Тестова улица Lidl"))
    for code, name, quantity, unit, amount in [
        ("81589", "Червени домати", "1", "kg", "1.60"),
        ("88589", "Розови домати", "1", "kg", "2.50"),
        ("80871", "Чери домати", "250", "g", "0.70"),
    ]:
        tomato = db.scalar(select(Product).join(GroceryIdentity).where(GroceryIdentity.source_product_code == code))
        tomato.name, tomato.normalized_name = name, name.casefold()
        tomato.package_quantity, tomato.package_unit = Decimal(quantity), unit
        db.add(NationalOffer(
            product_id=tomato.id, retailer_code="SIM_LIDL", price_eur=Decimal(amount),
            source_reference="https://supplier.example.invalid/tomatoes",
            observed_at=now, verified_at=now, verified_by="simulation", valid_until=now + timedelta(days=1),
        ))

from preview007_fixtures import seed as seed_preview007
seed_preview007(app, fixtures.TestingSessionLocal, root)

users = {
    "alice": {"id": "alice", "email": "alice@example.invalid", "name": "Alice"},
    "bob": {"id": "bob", "email": "bob@example.invalid", "name": "Bob"},
}
revoked = set()
passwords = dict.fromkeys(users, "simulation-password")
reset_codes = set()


def fake_provider(path, method="GET", session=None, payload=None):
    if path == "/email-otp/request-password-reset":
        name = payload["email"].split("@")[0]
        if name in users:
            reset_codes.add(name)
        return {"success": True}, None
    if path == "/email-otp/reset-password":
        name = payload["email"].split("@")[0]
        if name not in reset_codes or payload["otp"] != "123456":
            raise HTTPException(400, "Invalid simulation recovery code")
        reset_codes.remove(name)
        passwords[name] = payload["password"]
        revoked.add(name)
        return {"success": True}, None
    if path in ("/sign-in/email", "/sign-up/email"):
        name = payload["email"].split("@")[0]
        if name not in users or payload["password"] != passwords[name]:
            raise HTTPException(401, "Simulation credentials rejected")
        revoked.discard(name)
        return {"user": users[name]}, "simulation." + name
    name = (session or "").removeprefix("simulation.")
    if name not in users or name in revoked:
        raise HTTPException(401, "Simulation session expired")
    if path == "/token":
        return {"token": "simulation-jwt-" + name}, None
    if path == "/get-session":
        return {"user": users[name]}, None
    if path == "/sign-out":
        revoked.add(name)
        return {"success": True}, None
    raise HTTPException(404, "Simulation provider route missing")


mobile_auth.upstream = fake_provider


def simulation_user(authorization: str | None = Header(default=None)):
    name = (authorization or "").removeprefix("Bearer simulation-jwt-")
    if name not in users or name in revoked:
        raise HTTPException(401, "Simulation sign-in required")
    return Principal(name)


app.dependency_overrides[current_user] = simulation_user
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8775", "http://127.0.0.1:8775"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/__simulation/ocr")
def run_ocr():
    return {
        "is_simulation": True,
        "processed": process_one(fixtures.TestingSessionLocal),
    }


@app.get("/__simulation/route")
def route_example():
    from itertools import permutations

    matrix = {
        ("Home", "A"): 1,
        ("A", "Home"): 1,
        ("Home", "B"): 2,
        ("B", "Home"): 2,
        ("A", "B"): 1,
        ("B", "A"): 1,
    }
    routes = [
        (
            ["Home", *order, "Home"],
            sum(matrix[a, b] for a, b in zip(["Home", *order], [*order, "Home"])),
        )
        for order in permutations(["A", "B"])
    ]
    order, distance = min(routes, key=lambda p: p[1])
    return {
        "is_simulation": True,
        "proposed_order": order,
        "distance_km": distance,
        "distance_source": "synthetic test matrix",
        "real_directions_available": False,
        "travel_cost_included": False,
    }


@app.post("/__simulation/approve")
def approve_example():
    from app.workflows import ReviewSubmission
    from app.marketplace import PriceCache
    from app.write_api import review, ReviewInput

    with fixtures.TestingSessionLocal() as db:
        submission = db.scalar(
            select(ReviewSubmission)
            .join(PriceCache, PriceCache.id == ReviewSubmission.cache_id)
            .where(
                PriceCache.status == "PENDING",
                ReviewSubmission.owner_subject == "alice",
            )
        )
        if not submission:
            raise HTTPException(404, "No simulation submission")
        result = review(
            submission.id,
            ReviewInput(
                decision="APPROVED", note="Reviewed synthetic local receipt fixture"
            ),
            principal=Principal("simulation-admin", "admin"),
            db=db,
        )
        return {"is_simulation": True, "result": result}
