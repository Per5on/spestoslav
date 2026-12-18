"""The kolkostruva.bg loader: category mapping, aggregation rules and idempotent, age-safe loading."""

import json
import os
import sys
import zipfile
from decimal import Decimal
from pathlib import Path

import pytest
from app.db import Base, normalize_database_url
from app.main import app  # noqa: F401 — register runtime models
from app.models import Category, Retailer
from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import load_kolkostruva_prices as loader  # noqa: E402

HEADER = "Населено място,Търговски обект,Наименование на продукта,Код на продукта,Категория,Цена на дребно,Цена в промоция"


def make_zip(tmp_path):
    files = {
        "Бурлекс (Тест)_1.csv": [
            "68134,Магазин,МАСЛО А 125ГР,B1,901,1.50,",
            "68134,Магазин,МАСЛО Б 250ГР,B2,901,2.90,",
            "68134,Магазин,ХЛЯБ,B3,902,1.10,",
        ],
        "Билла (Тест)_2.csv": [
            "68134,Билла 1,МАСЛО,X1,901,1.39,",
            "68134,Билла 2,МАСЛО,X1,901,1.45,1.20",
            "68134,Билла 2,МАСЛО ДРУГО,X2,901,2.00,1.80",
            "00001 ,Билла 3,МАСЛО,X1,901,3.00,",
            "0068134,Билла 4,МАСЛО,X1,901,2.50,",
            "abc,Билла 5,МАСЛО,X1,901,2.50,",
            "10447,Билла 6,МАСЛО,X1,901,0,",
            "10447,Билла 6,НЕИЗВЕСТНО,X9,777,1.00,",
        ],
        "T Market (Тест)_3.csv": ["7702,гр. Бяла Слатина,МАСЛО,T1,901,1.99,"],
        "Непозната верига_4.csv": ["68134,Магазин,МАСЛО,Z1,901,0.50,"],
    }
    path = tmp_path / "2026-12-01.zip"
    with zipfile.ZipFile(path, "w") as archive:
        for name, rows in files.items():
            archive.writestr(name, "\ufeff" + HEADER + "\n" + "\n".join(rows) + "\n")
    catalogue = tmp_path / "catalogue.json"
    catalogue.write_text(
        json.dumps(
            {
                "products": [
                    {"source_category": "Краве масло от 125 гр. до 250 гр.", "source_product_code": "B1"},
                    {"source_category": "Краве масло от 125 гр. до 250 гр.", "source_product_code": "B2"},
                    {"source_category": "Бял хляб", "source_product_code": "B3"},
                    {"source_category": "Няма в файла", "source_product_code": "NOPE"},
                ]
            }
        ),
        encoding="utf-8",
    )
    return path, catalogue


def test_category_map_joins_burlex_codes_and_skips_unmatched_labels(tmp_path):
    path, catalogue = make_zip(tmp_path)
    with zipfile.ZipFile(path) as archive:
        assert loader.category_map(archive, catalogue) == {
            901: "Краве масло от 125 гр. до 250 гр.",
            902: "Бял хляб",
        }


def test_minimart_uses_registered_entity_and_existing_retailer_code():
    assert loader.retailer_code("daily/МИНИМАРТ (БГК АД)_207064349.csv") == "mini_mart"
    assert loader.retailer_code("МИНИМАРТ (ДРУГ)_123.csv") is None


def test_settlement_codes_are_padded_and_invalid_ones_rejected():
    assert loader.settlement_code("7702") == "07702"
    assert loader.settlement_code("702") == "00702"
    assert loader.settlement_code("068134") == "68134"
    assert loader.settlement_code("1234567") is None
    assert loader.settlement_code("abc") is None
    assert loader.settlement_code("") is None


def test_aggregate_keeps_lowest_prices_and_counts_what_it_skips(tmp_path):
    path, catalogue = make_zip(tmp_path)
    with zipfile.ZipFile(path) as archive:
        categories = loader.category_map(archive, catalogue)
        rows, stats = loader.aggregate(archive, categories)
    by_key = {(r[0], r[1], r[2]): r for r in rows}
    billa = by_key[("billa", "68134", 901)]
    assert billa[3] == Decimal("1.39") and billa[4] == Decimal("1.20") and billa[5] == 4
    assert by_key[("t_market", "07702", 901)][3] == Decimal("1.99")
    assert ("billa", "00001", 901) in by_key
    assert ("burlex", "68134", 902) in by_key
    assert not any(r[0] not in {"billa", "burlex", "t_market"} for r in rows)
    assert stats["rows_in_unmapped_categories"] == 1
    assert stats["rows_with_bad_settlement"] == 1
    assert stats["rows_with_bad_price"] == 1
    assert stats["files_for_unlisted_chains"] == 1


class RegistryCursor:
    def __init__(self, connection):
        self.connection = connection
        self.result = []

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def execute(self, query, params=None):
        self.connection.queries.append(query)
        if query == "SELECT code FROM catalog_retailers":
            self.result = [(code,) for code in self.connection.known]
        elif query.startswith("SELECT count(*)"):
            self.result = [(0,)]

    def fetchall(self):
        return self.result

    def fetchone(self):
        return self.result[0]

    def executemany(self, query, values):
        self.connection.writes.append((query, list(values)))


class RegistryConnection:
    def __init__(self, known):
        self.known = known
        self.queries = []
        self.writes = []

    def cursor(self):
        return RegistryCursor(self)


def test_load_rejects_unknown_retailers_before_any_writes():
    conn = RegistryConnection({"billa", "burlex"})
    rows = [("billa", "68134", 901, Decimal("1.39"), None, 1),
            ("t_market", "07702", 901, Decimal("1.99"), None, 1)]
    with pytest.raises(ValueError, match="t_market"):
        loader.load(conn, {901: "Краве масло"}, rows, "2026-12-01")
    assert conn.writes == []


def test_load_writes_only_after_all_retailers_are_validated():
    conn = RegistryConnection({"billa", "burlex", "t_market"})
    rows = [("billa", "68134", 901, Decimal("1.39"), None, 1),
            ("t_market", "07702", 901, Decimal("1.99"), None, 1)]
    written, current = loader.load(conn, {901: "Краве масло"}, rows, "2026-12-01")
    assert written == 2 and current == 0
    assert len(conn.writes) == 2


requires_database = pytest.mark.skipif(
    not os.getenv("TEST_DATABASE_URL"), reason="Disposable PostgreSQL required"
)


@requires_database
def test_load_is_repeatable_and_never_replaces_newer_data_with_older(tmp_path):
    path, catalogue = make_zip(tmp_path)
    url = os.environ["TEST_DATABASE_URL"]
    engine = create_engine(normalize_database_url(url))
    Base.metadata.create_all(engine)
    with Session(engine) as db:
        db.merge(
            Category(code="groceries", name_bg="Храни", name_en="Groceries", description_bg="Храни",
                     description_en="Groceries", sort_order=1, active=True)
        )
        db.flush()
        for code in ("billa", "burlex", "t_market"):
            db.merge(Retailer(code=code, name=code, category_code="groceries"))
        db.commit()
    with zipfile.ZipFile(path) as archive:
        categories = loader.category_map(archive, catalogue)
        rows, _ = loader.aggregate(archive, categories)
    try:
        with loader.psycopg.connect(url) as conn:
            written, current = loader.load(conn, categories, rows, "2026-12-01")
            again, _ = loader.load(conn, categories, rows, "2026-12-01")
        assert written == again and current == written
        with engine.begin() as db:
            db.execute(text("UPDATE category_price_observations SET price_eur = 9.99, observed_on = '2026-12-05' "
                            "WHERE retailer_code = 'billa' AND category_code = 901 AND ekatte_code = '68134'"))
        with loader.psycopg.connect(url) as conn:
            loader.load(conn, categories, rows, "2026-12-01")
        with engine.connect() as db:
            kept = db.execute(text("SELECT price_eur, observed_on::text FROM category_price_observations "
                                   "WHERE retailer_code = 'billa' AND category_code = 901 AND ekatte_code = '68134'")).one()
        assert kept[0] == Decimal("9.99") and kept[1] == "2026-12-05"
    finally:
        with engine.begin() as db:
            db.execute(text("DELETE FROM category_price_observations WHERE category_code IN (901, 902)"))
            db.execute(text("DELETE FROM kolkostruva_categories WHERE category_code IN (901, 902)"))
