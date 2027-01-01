import uuid

from fastapi.testclient import TestClient
from sqlalchemy import create_engine, event, select
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.db import Base, get_db
from app.main import app, _station_matches_by_locality
from app.models import AlternativeFuelStation, Locality, Category, Product, Retailer, StoreBranch
from app.marketplace import CurrentPrice, ProductBarcode, Promotion
from datetime import datetime, timedelta, timezone

engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)


@event.listens_for(engine, "connect")
def register_unicode_lower(dbapi_connection, _connection_record):
    dbapi_connection.create_function(
        "lower",
        1,
        lambda value: value.casefold() if value is not None else None,
        deterministic=True,
    )


TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def setup_function():
    Base.metadata.create_all(bind=engine)
    with TestingSessionLocal() as db:
        locality_id = uuid.uuid4()
        db.add(
            Locality(
                id=locality_id,
                source="TEST",
                source_id="sofia-test",
                name="Sofija",
                name_bg="София",
                name_latin="Sofija",
                type="CITY",
                municipality="Столична",
                region="София (столица)",
                on_map=True,
            )
        )

        db.add(Category(code="FOOD", name_bg="Храни", name_en="Groceries"))
        db.flush()
        db.add(Retailer(code="TEST", name="Test Market", category_code="FOOD"))
        product_id, branch_id = uuid.uuid4(), uuid.uuid4()
        db.add(
            Product(
                id=product_id,
                category_code="FOOD",
                barcode="3800000000003",
                name="Test product",
                normalized_name="test product",
            )
        )
        db.flush()
        db.add(
            ProductBarcode(
                product_id=product_id,
                barcode="3800000000003",
                source="TEST",
                verified=True,
            )
        )
        db.add(
            StoreBranch(
                id=branch_id,
                retailer_code="TEST",
                locality_id=locality_id,
                address="Main street 1",
            )
        )
        db.flush()
        db.add(
            CurrentPrice(
                product_id=product_id,
                branch_id=branch_id,
                price_eur=1.25,
                source="TEST",
                verified_at=datetime.now(timezone.utc),
            )
        )
        db.add(
            Promotion(
                product_id=product_id,
                branch_id=branch_id,
                promotional_price_eur=0.99,
                regular_price_eur=1.25,
                starts_at=datetime.now(timezone.utc) - timedelta(days=1),
                ends_at=datetime.now(timezone.utc) + timedelta(days=1),
                source="TEST",
                verified=True,
            )
        )
        db.commit()


def teardown_function():
    Base.metadata.drop_all(bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


def test_search_by_bulgarian_name():
    response = client.get("/api/v1/localities", params={"q": "София"})
    assert response.status_code == 200
    result = response.json()[0]
    assert result["name_bg"] == "София"
    assert result["municipality"] == "Столична"
    assert result["postal_codes"] == []


def test_search_by_common_english_spelling():
    response = client.get("/api/v1/localities", params={"q": "Sofia"})
    assert response.status_code == 200
    assert response.json()[0]["name_latin"] == "Sofija"


def test_two_character_prefix_ranks_before_contains_matches():
    with TestingSessionLocal() as db:
        for index in range(25):
            db.add(
                Locality(
                    source="TEST",
                    source_id=f"contains-{index}",
                    name=f"Asova {index}",
                    name_bg=f"Асова {index}",
                    type="VILLAGE",
                    on_map=True,
                )
            )
            db.flush()
            db.add(StoreBranch(retailer_code="TEST", locality_id=db.scalar(
                select(Locality.id).where(Locality.source_id == f"contains-{index}")
            ), address=f"Test address {index}"))
        db.commit()
    for query in ("Со", "So"):
        response = client.get("/api/v1/localities", params={"q": query})
        assert response.status_code == 200
        assert len(response.json()) == 20
        assert response.json()[0]["name_bg"] == "София"


def test_prefix_and_contains_groups_are_each_alphabetical():
    with TestingSessionLocal() as db:
        for latin, bulgarian, locality_type in (
            ("Visoko", "Високо", "CITY"),
            ("Sozopol", "Созопол", "CITY"),
            ("Asovo", "Асово", "VILLAGE"),
            ("Sovata", "Совата", "VILLAGE"),
        ):
            db.add(
                Locality(
                    source="TEST",
                    source_id=latin,
                    name=latin,
                    name_latin=latin,
                    name_bg=bulgarian,
                    type=locality_type,
                    on_map=True,
                )
            )
        db.flush()
        for latin, _, _ in (
            ("Visoko", "Високо", "CITY"),
            ("Sozopol", "Созопол", "CITY"),
            ("Asovo", "Асово", "VILLAGE"),
            ("Sovata", "Совата", "VILLAGE"),
        ):
            locality_id = db.scalar(select(Locality.id).where(Locality.source_id == latin))
            db.add(StoreBranch(retailer_code="TEST", locality_id=locality_id, address=f"{latin} address"))
        db.commit()

    for query in ("Со", "SO"):
        response = client.get("/api/v1/localities", params={"q": query})
        assert response.status_code == 200
        assert [row["name_bg"] for row in response.json()] == [
            "Совата",
            "Созопол",
            "София",
            "Асово",
            "Високо",
        ]


def test_locality_search_treats_sql_wildcards_literally():
    for query in ("%%", "__"):
        assert client.get("/api/v1/localities", params={"q": query}).json() == []


def test_postal_search_is_removed():
    response = client.get("/api/v1/localities", params={"q": "1000"})
    assert response.status_code == 200
    assert response.json() == []


def test_barcode_lookup():
    response = client.get("/api/v1/products/barcode/3800000000003")
    assert response.status_code == 200
    assert response.json()["name"] == "Test product"


def test_store_list_is_limited_to_registered_active_branches():
    locality_id = client.get("/api/v1/localities", params={"q": "София"}).json()[0][
        "id"
    ]
    response = client.get("/api/v1/stores", params={"locality_id": locality_id})
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["retailer_name"] == "Test Market"


def test_current_prices_and_promotions():
    prices = client.get("/api/v1/prices/current").json()
    assert len(prices) == 1
    locality = client.get("/api/v1/localities", params={"q": "София"}).json()[0]["id"]
    for category, expected in (("FOOD", prices), ("fuel", [])):
        response = client.get("/api/v1/prices/current", params={
            "locality_id": locality, "category_code": category,
        })
        assert response.status_code == 200
        assert response.json() == expected
    offers = client.get("/api/v1/promotions").json()
    assert len(offers) == 1
    assert offers[0]["promotional_price_eur"] == 0.99


def test_merchant_directory_lists_active_addresses_with_bounded_paging():
    with TestingSessionLocal.begin() as db:
        locality_id = db.scalar(select(Locality.id))
        db.add_all([
            StoreBranch(retailer_code="TEST", locality_id=locality_id, address="Main street 2"),
            StoreBranch(retailer_code="TEST", locality_id=locality_id, address="Inactive", active=False),
        ])

    first = client.get("/api/v1/merchant-directory", params={"limit": 1})
    assert first.status_code == 200
    page = first.json()
    branch = page["branches"][0]
    assert branch["retailer_name"] == "Test Market"
    assert branch["category_code"] == "FOOD"
    assert branch["locality_name"] == "София"
    assert branch["address"] == "Main street 1"
    assert branch["locality_match_scope"] == "CANONICAL"
    assert branch["source"] == "MANUAL"
    assert page["next_offset"] == 1

    last = client.get("/api/v1/merchant-directory", params={"limit": 1, "offset": 1}).json()
    assert [branch["address"] for branch in last["branches"]] == ["Main street 2"]
    assert last["next_offset"] is None
    assert client.get("/api/v1/merchant-directory", params={"offset": 2}).json() == {
        "branches": [],
        "retailers": [{"code": "TEST", "name": "Test Market", "category_code": "FOOD"}],
        "next_offset": None,
    }
    assert client.get("/api/v1/merchant-directory", params={"limit": 201}).status_code == 422

    assert page["retailers"] == [
        {"code": "TEST", "name": "Test Market", "category_code": "FOOD"},
    ]
    grocery_filter = client.get(
        "/api/v1/merchant-directory", params={"category_code": "groceries"}
    ).json()
    assert [item["retailer_name"] for item in grocery_filter["branches"]] == [
        "Test Market", "Test Market",
    ]
    assert client.get(
        "/api/v1/merchant-directory", params={"category_code": "technology"}
    ).json()["branches"] == []

    with TestingSessionLocal.begin() as db:
        db.add(Category(code="technology", name_bg="Техника", name_en="Technology"))
        db.flush()
        db.add(Retailer(code="ZORA", name="Зора", category_code="technology"))
        db.flush()
        locality_id = db.scalar(select(Locality.id))
        db.add(StoreBranch(
            retailer_code="ZORA", locality_id=locality_id, address="Technology street 1"
        ))

    zora = client.get(
        "/api/v1/merchant-directory",
        params={"category_code": "technology", "retailer_code": "ZORA"},
    )
    assert zora.status_code == 200
    assert [branch["retailer_name"] for branch in zora.json()["branches"]] == ["Зора"]
    assert zora.json()["next_offset"] is None
    assert zora.json()["retailers"] == [
        {"code": "ZORA", "name": "Зора", "category_code": "technology"},
    ]


def test_merchant_directory_keeps_source_text_branches_without_locality_ids():
    with TestingSessionLocal.begin() as db:
        db.add(StoreBranch(
            retailer_code="TEST",
            locality_id=None,
            city="Приселци",
            settlement="Приселци",
            municipality="Аврен",
            region="Варна",
            address="ул. Централна",
            source="THIRD_PARTY_DIRECTORY",
        ))

    response = client.get(
        "/api/v1/merchant-directory", params={"retailer_code": "TEST"}
    )
    assert response.status_code == 200
    branch = next(
        item for item in response.json()["branches"]
        if item["address"] == "ул. Централна"
    )
    assert branch["locality_id"] is None
    assert branch["locality_name"] == "Приселци"
    assert branch["municipality"] == "Аврен"
    assert branch["region"] == "Варна"
    assert branch["locality_match_scope"] == "SOURCE_TEXT"
    assert branch["source"] == "THIRD_PARTY_DIRECTORY"


def test_search_hides_localities_without_supported_active_vendors():
    with TestingSessionLocal.begin() as db:
        db.add(Locality(
            source="TEST", source_id="empty-sofia", name="Sofia Empty",
            name_bg="София Празна", name_latin="Sofia Prazna",
            type="CITY", on_map=True,
        ))
        inactive_category = Category(code="inactive", name_bg="Неактивна", name_en="Inactive", active=False)
        db.add(inactive_category)
        db.flush()
        db.add(Retailer(code="INACTIVE", name="Inactive Market", category_code="inactive"))
        empty_id = db.scalar(select(Locality.id).where(Locality.source_id == "empty-sofia"))
        db.add(StoreBranch(retailer_code="INACTIVE", locality_id=empty_id, address="Inactive vendor"))
        sofia_id = db.scalar(select(Locality.id).where(Locality.source_id == "sofia-test"))
        db.add(StoreBranch(
            retailer_code="INACTIVE", locality_id=sofia_id,
            address="Inactive category in active locality",
        ))

    response = client.get("/api/v1/localities", params={"q": "София"})
    assert response.status_code == 200
    assert [row["name_bg"] for row in response.json()] == ["София"]
    stores = client.get("/api/v1/stores", params={"locality_id": response.json()[0]["id"]})
    assert stores.status_code == 200
    assert [row["address"] for row in stores.json()] == ["Main street 1"]
    assert client.get("/api/v1/localities", params={"q": "Празна"}).json() == []


def test_locality_with_assigned_ev_station_is_searchable():
    with TestingSessionLocal.begin() as db:
        locality_id = db.scalar(select(Locality.id))
        db.add(AlternativeFuelStation(
            station_type="EV",
            locality_id=locality_id,
            source_name="TEST",
            dedup_key="ev-test",
            connector_details=[],
            raw_data={},
        ))
    response = client.get("/api/v1/localities", params={"q": "София"})
    assert response.status_code == 200
    assert response.json()[0]["name_bg"] == "София"



def test_alternative_fuel_only_locality_is_excluded_from_picker():
    with TestingSessionLocal.begin() as db:
        locality_id = uuid.uuid4()
        db.add(Locality(
            id=locality_id, source="TEST", source_id="ev-only-town",
            name="Evonlytown", name_bg="ЕВ Само", name_latin="Evonlytown",
            type="CITY", on_map=True,
        ))
        db.flush()
        db.add(AlternativeFuelStation(
            station_type="EV", locality_id=locality_id, source_name="TEST",
            dedup_key="ev-only-picker-test", connector_details=[], raw_data={},
        ))
    response = client.get("/api/v1/localities", params={"q": "ЕВ Само"})
    assert response.status_code == 200
    assert response.json() == []

def test_unassigned_cng_station_does_not_expand_locality_picker():
    with TestingSessionLocal.begin() as db:
        locality_id = uuid.uuid4()
        db.add(Locality(
            id=locality_id, source="TEST", source_id="cng-town",
            name="Cngtown", name_bg="Кенджитаун", name_latin="Cngtown",
            type="CITY", on_map=True,
        ))
        db.flush()
        db.add(AlternativeFuelStation(
            station_type="CNG", locality_id=None, source_name="TEST",
            dedup_key="cng-city-test", connector_details=[],
            raw_data={"city": "Cngtown"},
        ))
    response = client.get("/api/v1/localities", params={"q": "Кенджитаун"})
    assert response.status_code == 200
    assert response.json() == []


def test_unassigned_ev_station_does_not_expand_locality_picker():
    with TestingSessionLocal.begin() as db:
        locality_id = uuid.uuid4()
        db.add(Locality(
            id=locality_id, source="TEST", source_id="ev-town",
            name="Evgrad", name_bg="Евград", name_latin="Evgrad",
            type="CITY", on_map=True,
        ))
        db.flush()
        db.add(AlternativeFuelStation(
            station_type="EV", locality_id=None, address="ул. Централна, Евград 5000",
            source_name="TEST", dedup_key="ev-address-test",
            connector_details=[], raw_data={},
        ))
    response = client.get("/api/v1/localities", params={"q": "Евград"})
    assert response.status_code == 200
    assert response.json() == []



def test_unassigned_cng_station_does_not_expand_locality_picker_by_municipality():
    with TestingSessionLocal.begin() as db:
        locality_id = uuid.uuid4()
        db.add(Locality(
            id=locality_id, source="TEST", source_id="cng-municipality-town",
            name="Cngmunicipalitytown", name_bg="Градче", name_latin="Cngmunicipalitytown",
            type="TOWN", municipality="CNG Municipality", region="Test Region",
        ))
        db.flush()
        db.add(AlternativeFuelStation(
            station_type="CNG", locality_id=None, source_name="TEST",
            dedup_key="cng-municipality-test", connector_details=[],
            raw_data={"municipality": "CNG Municipality"},
        ))
    response = client.get("/api/v1/localities", params={"q": "Градче"})
    assert response.status_code == 200
    assert response.json() == []


def test_unassigned_ev_station_does_not_expand_locality_picker_by_municipality():
    with TestingSessionLocal.begin() as db:
        locality_id = uuid.uuid4()
        db.add(Locality(
            id=locality_id, source="TEST", source_id="ev-municipality-town",
            name="EVMunicipalityTown", name_bg="ЕВ Градче", name_latin="EVMunicipalityTown",
            type="VILLAGE", municipality="EV Municipality", region="Test Region",
        ))
        db.flush()
        db.add(AlternativeFuelStation(
            station_type="EV", locality_id=None,
            address="улица Без значение 123, EV Municipality",
            source_name="TEST", dedup_key="ev-municipality-test",
            connector_details=[], raw_data={},
        ))
    response = client.get("/api/v1/localities", params={"q": "ЕВ Градче"})
    assert response.status_code == 200
    assert response.json() == []

def test_duplicate_settlement_names_from_station_match_do_not_expand_picker():
    with TestingSessionLocal.begin() as db:
        for suffix in ("one", "two"):
            db.add(Locality(
                source="TEST", source_id=f"ambiguous-{suffix}",
                name="Byala", name_bg="Бяла", name_latin="Byala",
                municipality=f"Municipality {suffix}", region=f"Region {suffix}", type="TOWN", on_map=True,
            ))
        db.flush()
        db.add(AlternativeFuelStation(
            station_type="CNG", locality_id=None, source_name="TEST",
            dedup_key="ambiguous-cng", connector_details=[],
            raw_data={"city": "Byala"},
        ))
    response = client.get("/api/v1/localities", params={"q": "Бяла"})
    assert response.status_code == 200
    assert response.json() == []



def test_alternative_fuel_endpoint_returns_station_address_and_settlement_scope():
    with TestingSessionLocal.begin() as db:
        locality_id = db.scalar(select(Locality.id))
        db.add(AlternativeFuelStation(
            station_type="EV", locality_id=None,
            address="бул. Централен 12, София 1000",
            operator_name="Test Charge", venue_name="Central charger",
            source_name="TEST", dedup_key="ev-api-settlement",
            connector_details=[{"type": "CCS"}], raw_data={},
        ))
    response = client.get("/api/v1/alternative-fuel-stations", params={"locality_id": str(locality_id)})
    assert response.status_code == 200
    station = next(row for row in response.json() if row["operator_name"] == "Test Charge")
    assert station["match_scope"] == "settlement"
    assert station["address"] == "бул. Централен 12, София 1000"
    assert station["connector_details"] == [{"type": "CCS"}]
    assert "latitude" not in station and "longitude" not in station


def test_alternative_fuel_endpoint_marks_cng_municipality_scope():
    with TestingSessionLocal.begin() as db:
        locality_id = uuid.uuid4()
        db.add(Locality(
            id=locality_id, source="TEST", source_id="api-cng-town",
            name="Cngtown", name_bg="Кенджитаун", name_latin="Cngtown",
            type="TOWN", municipality="CNG Municipality", region="Test Region",
        ))
        db.flush()
        db.add(AlternativeFuelStation(
            station_type="CNG", locality_id=None, source_name="TEST",
            dedup_key="cng-api-municipality", connector_details=[],
            raw_data={"municipality": "CNG Municipality"},
        ))
    response = client.get("/api/v1/alternative-fuel-stations", params={"locality_id": str(locality_id)})
    assert response.status_code == 200
    assert response.json()[0]["match_scope"] == "municipality"
    assert response.json()[0]["municipality"] == "CNG Municipality"


def test_alternative_fuel_endpoint_returns_empty_for_unmatched_locality():
    with TestingSessionLocal.begin() as db:
        locality_id = uuid.uuid4()
        db.add(Locality(
            id=locality_id, source="TEST", source_id="api-empty",
            name="Emptytown", name_bg="Празноград", type="TOWN",
            municipality="Empty Municipality", region="Test Region",
        ))
    response = client.get("/api/v1/alternative-fuel-stations", params={"locality_id": str(locality_id)})
    assert response.status_code == 200
    assert response.json() == []


def test_alternative_fuel_endpoint_accepts_common_cng_latin_variant():
    with TestingSessionLocal.begin() as db:
        locality_id = db.scalar(select(Locality.id))
        db.add(AlternativeFuelStation(
            station_type="CNG", locality_id=None, source_name="TEST", operator_name="CNG Sofia test",
            dedup_key="cng-api-sofia-variant", connector_details=[],
            raw_data={"city": "Sofia"},
        ))
    response = client.get("/api/v1/alternative-fuel-stations", params={"locality_id": str(locality_id)})
    assert response.status_code == 200
    station = next(row for row in response.json() if row["operator_name"] == "CNG Sofia test")
    assert station["match_scope"] == "settlement"


def test_alternative_fuel_endpoint_marks_ev_municipality_scope_and_keeps_address():
    with TestingSessionLocal.begin() as db:
        locality_id = uuid.uuid4()
        db.add(Locality(
            id=locality_id, source="TEST", source_id="api-ev-town",
            name="EVMunicipalityTown", name_bg="ЕВ Градче",
            name_latin="EVMunicipalityTown", type="VILLAGE",
            municipality="EV Municipality", region="Test Region",
        ))
        db.flush()
        db.add(AlternativeFuelStation(
            station_type="EV", locality_id=None,
            address="улица Без значение 123, EV Municipality",
            source_name="TEST", operator_name="EV Municipality charger",
            dedup_key="ev-api-municipality", connector_details=[], raw_data={},
        ))
    response = client.get("/api/v1/alternative-fuel-stations", params={"locality_id": str(locality_id)})
    assert response.status_code == 200
    station = response.json()[0]
    assert station["match_scope"] == "municipality"
    assert station["address"] == "улица Без значение 123, EV Municipality"



def test_station_locality_matches_are_cached_and_invalidated_after_station_changes():
    with TestingSessionLocal() as db:
        first = _station_matches_by_locality(db)
        second = _station_matches_by_locality(db)
        assert second is first

        locality = db.scalar(select(Locality))
        station = AlternativeFuelStation(
            station_type="CNG",
            source_name="TEST",
            dedup_key="cached-station",
            raw_data={"city": "Sofija"},
        )
        db.add(station)
        db.flush()

        refreshed = _station_matches_by_locality(db)
        assert refreshed is not first
        assert station.id in refreshed[locality.id]
        assert refreshed[locality.id][station.id] == "settlement"
