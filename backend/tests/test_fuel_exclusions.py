"""BENITA and SNG must not appear in fuel retailer or station listings."""

from datetime import datetime, timezone
from uuid import uuid4

from fastapi.testclient import TestClient
from sqlalchemy import select

import test_locality_search as fixture
from app.db import get_db
from app.main import app
from app.marketplace import CurrentPrice
from app.models import (
    AlternativeFuelStation,
    Category,
    Locality,
    Product,
    Retailer,
    StoreBranch,
)
from app.workflows import NationalOffer

client = TestClient(app)


def setup_function():
    fixture.setup_function()
    app.dependency_overrides[get_db] = fixture.override_get_db


def teardown_function():
    fixture.teardown_function()


def test_benita_and_sng_are_excluded_from_all_fuel_directory_surfaces():
    now = datetime.now(timezone.utc)
    with fixture.TestingSessionLocal.begin() as db:
        locality_id = db.scalar(select(Locality.id))
        db.add(Category(code="fuel", name_bg="Горива", name_en="Fuel"))
        product = Product(
            id=uuid4(),
            category_code="fuel",
            name="Test petrol",
            normalized_name="test petrol",
        )
        db.add(product)
        db.add_all(
            [
                Retailer(
                    code="benita", name="BENITA",
                    category_code="fuel", active=True,
                ),
                Retailer(
                    code="sng", name="SNG",
                    category_code="fuel", active=True,
                ),
                Retailer(
                    code="eko", name="EKO",
                    category_code="fuel", active=True,
                ),
            ]
        )
        db.flush()
        branch_ids = {code: uuid4() for code in ("benita", "sng", "eko")}
        for code, branch_id in branch_ids.items():
            db.add(
                StoreBranch(
                    id=branch_id,
                    retailer_code=code,
                    locality_id=locality_id,
                    address=f"{code} test address",
                )
            )
            db.add(
                CurrentPrice(
                    product_id=product.id,
                    branch_id=branch_id,
                    price_eur=1.50,
                    source="TEST",
                    verified_at=now,
                )
            )
            db.add(
                NationalOffer(
                    product_id=product.id,
                    retailer_code=code,
                    price_eur=1.45,
                    source_reference=f"https://example.test/{code}",
                    verified_at=now,
                    verified_by="test",
                    valid_until=now.replace(year=now.year + 1),
                )
            )
        for code, operator in (("benita", "BENITA"), ("sng", "SNG")):
            db.add(
                AlternativeFuelStation(
                    station_type="CNG",
                    operator_name=operator,
                    locality_id=locality_id,
                    address=f"{operator} CNG",
                    source_name="TEST",
                    source_record_id=f"{code.upper()}_CNG",
                    dedup_key=f"{code.upper()}_CNG",
                )
            )

    locality_id = str(locality_id)
    snapshot = client.get(
        "/api/v1/fuel-snapshot", params={"locality_id": locality_id}
    ).json()
    snapshot_store_codes = {row["retailer_code"] for row in snapshot["stores"]}
    assert "eko" in snapshot_store_codes
    assert not snapshot_store_codes & {"benita", "sng"}
    assert {row["branch_id"] for row in snapshot["prices"]} == {
        str(branch_ids["eko"])
    }

    catalogue = client.get(
        "/api/v1/catalog", params={"category_code": "fuel"}
    ).json()
    assert {row["code"] for row in catalogue["retailers"]} == {"eko"}

    directory = client.get("/api/v1/merchant-directory").json()
    assert not (
        {row["retailer_code"] for row in directory["branches"]}
        & {"benita", "sng"}
    )

    stations = client.get(
        "/api/v1/alternative-fuel-stations",
        params={"locality_id": locality_id},
    ).json()
    assert stations == []

    hours = client.get(
        "/api/v1/working-hours", params={"locality_id": locality_id}
    ).json()
    hour_retailers = {row["retailer_name"] for row in hours["branches"]}
    assert "EKO" in hour_retailers
    assert not hour_retailers & {"BENITA", "SNG"}

    prices = client.get(
        "/api/v1/prices/current",
        params={"locality_id": locality_id, "category_code": "fuel"},
    ).json()
    assert {row["branch_id"] for row in prices} == {str(branch_ids["eko"])}

    offers = client.get(
        "/api/v1/national-offers", params={"category_code": "fuel"}
    ).json()
    assert {row["retailer_code"] for row in offers} == {"eko"}
