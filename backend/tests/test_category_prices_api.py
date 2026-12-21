"""GET /api/v1/category-prices returns the lowest retailer price per basket category for one locality."""

import uuid
from datetime import date
from decimal import Decimal

import pytest
import test_locality_search as fixture
from app.db import get_db
from app.main import app
from app.models import (
    CategoryPriceObservation,
    KolkostruvaCategory,
    Locality,
    LocalityEkatte,
    Retailer,
)
from sqlalchemy import select


@pytest.fixture(autouse=True)
def database():
    fixture.setup_function()
    app.dependency_overrides[get_db] = fixture.override_get_db
    yield
    fixture.teardown_function()


def seed(ekatte="68134"):
    with fixture.TestingSessionLocal.begin() as db:
        locality_id = db.scalar(select(Locality.id))
        db.add(
            LocalityEkatte(
                locality_id=locality_id,
                ekatte_code=ekatte,
                source_reference="TEST",
                source_as_of=date(2026, 12, 1),
            )
        )
        for code in ("billa", "lidl"):
            db.add(Retailer(code=code, name=code, category_code="FOOD"))
        db.add_all(
            [
                KolkostruvaCategory(category_code=12, label="Краве масло от 125 гр. до 250 гр."),
                KolkostruvaCategory(category_code=52, label="Банани 1кг"),
            ]
        )
        db.flush()
        observed = date(2026, 12, 1)
        db.add_all(
            [
                CategoryPriceObservation(retailer_code="lidl", ekatte_code=ekatte, category_code=12,
                                         price_eur=Decimal("1.39"), promo_price_eur=Decimal("1.45"),
                                         item_count=34, observed_on=observed),
                CategoryPriceObservation(retailer_code="billa", ekatte_code=ekatte, category_code=12,
                                         price_eur=Decimal("1.29"), item_count=24, observed_on=observed),
                CategoryPriceObservation(retailer_code="billa", ekatte_code=ekatte, category_code=52,
                                         price_eur=Decimal("1.84"), item_count=2, observed_on=observed),
                CategoryPriceObservation(retailer_code="billa", ekatte_code="10447", category_code=12,
                                         price_eur=Decimal("9.99"), item_count=1, observed_on=observed),
            ]
        )
        return str(locality_id)


def test_returns_categories_with_cheapest_offer_first_and_only_for_this_place():
    locality_id = seed()
    body = fixture.client.get("/api/v1/category-prices", params={"locality_id": locality_id}).json()
    assert body["ekatte_code"] == "68134" and body["locality_id"] == locality_id
    assert [c["category_code"] for c in body["categories"]] == [12, 52]
    butter = body["categories"][0]
    assert butter["label"] == "Краве масло от 125 гр. до 250 гр."
    assert [o["retailer_code"] for o in butter["offers"]] == ["billa", "lidl"]
    first = butter["offers"][0]
    assert {
        key: first[key] for key in (
            "retailer_code", "price_eur", "promo_price_eur", "item_count", "observed_on", "source"
        )
    } == {
        "retailer_code": "billa", "price_eur": "1.2900", "promo_price_eur": None,
        "item_count": 24, "observed_on": "2026-12-01", "source": "kolkostruva.bg",
    }
    assert first["collected_at"] is not None
    assert butter["offers"][1]["promo_price_eur"] == "1.4500"
    assert "9.9900" not in str(body)


def test_locality_without_ekatte_or_data_returns_an_empty_list_not_an_error():
    with fixture.TestingSessionLocal() as db:
        locality_id = str(db.scalar(select(Locality.id)))
    response = fixture.client.get("/api/v1/category-prices", params={"locality_id": locality_id})
    assert response.status_code == 200
    assert response.json() == {"locality_id": locality_id, "ekatte_code": None, "categories": []}


def test_locality_id_is_required_and_must_be_a_uuid():
    assert fixture.client.get("/api/v1/category-prices").status_code == 422
    assert fixture.client.get("/api/v1/category-prices", params={"locality_id": "x"}).status_code == 422
    unknown = str(uuid.uuid4())
    assert fixture.client.get("/api/v1/category-prices", params={"locality_id": unknown}).json()["categories"] == []
