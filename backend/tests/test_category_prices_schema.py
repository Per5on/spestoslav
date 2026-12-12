"""The category-price models and the 0010 migration must describe the same tables."""

import re
from pathlib import Path

from app.db import Base
from app import models  # noqa: F401 — register the tables

SQL = (Path(__file__).resolve().parents[1] / "migrations/sql/0010_category_prices.sql").read_text(
    encoding="utf-8"
)
TABLES = ("kolkostruva_categories", "category_price_observations")


def sql_columns(table):
    body = re.search(rf"CREATE TABLE IF NOT EXISTS {table} \((.*?)\n\);", SQL, re.S).group(1)
    return {
        line.split()[0]
        for line in body.splitlines()
        if line.strip() and not line.strip().startswith(("CONSTRAINT", "PRIMARY KEY"))
    }


def test_columns_match_the_migration():
    for name in TABLES:
        assert {c.name for c in Base.metadata.tables[name].columns} == sql_columns(name)


def test_constraint_and_index_names_match_the_migration():
    for name in TABLES:
        table = Base.metadata.tables[name]
        declared = {c.name for c in table.constraints if c.name} | {i.name for i in table.indexes}
        for item in declared:
            assert item in SQL, f"{item} is in the model but not in 0010_category_prices.sql"


def test_primary_keys_are_one_row_per_retailer_place_category():
    key = Base.metadata.tables["category_price_observations"].primary_key.columns.keys()
    assert key == ["retailer_code", "ekatte_code", "category_code"]
