"""Offline contract checks for the canonical ORM and split Alembic histories."""

from pathlib import Path

from alembic.config import Config
from alembic.script import ScriptDirectory
from sqlalchemy import CHAR, Numeric

from app.db import Base
from app import models, marketplace, workflows, grocery, technology  # noqa: F401


def _column(table_name, column_name):
    return Base.metadata.tables[table_name].c[column_name]


def _index_names(table_name):
    return {index.name for index in Base.metadata.tables[table_name].indexes}


def _check_names(table_name):
    return {
        constraint.name
        for constraint in Base.metadata.tables[table_name].constraints
        if constraint.name
    }


def test_legacy_column_contracts_match_the_inspected_preview_schema():
    assert _column("store_branches", "locality_id").nullable is True
    assert _column("store_branches", "retailer_name").type.length == 160
    assert _column("store_branches", "city").type.length == 120
    assert _column("inhabited_localities", "latitude").nullable is True

    assert _column("user_submissions", "submission_type").type.length == 24
    assert _column("user_submissions", "content").type.length == 4000
    assert _column("user_submissions", "status").type.length == 16
    assert "location_label" in Base.metadata.tables["user_submissions"].c
    assert "locality_id" not in Base.metadata.tables["user_submissions"].c

    currency = _column("price_observations", "currency").type
    assert isinstance(currency, CHAR) and currency.length == 3
    for name in ("price_eur", "regular_price_eur"):
        column = _column("price_observations", name)
        assert isinstance(column.type, Numeric)
        assert (column.type.precision, column.type.scale) == (12, 4)
    assert _column("price_observations", "created_at").nullable is False


def test_timestamp_fields_keep_distinct_meanings_and_defaults():
    for table in ("current_prices", "price_cache", "price_observations", "national_offers"):
        observed = _column(table, "observed_at")
        collected = _column(table, "collected_at")
        assert observed.nullable is True
        assert observed.server_default is None
        assert collected.nullable is True
        assert collected.server_default is not None

    assert _column("price_observations", "verified_at").nullable is True
    assert _column("price_observations", "legacy_price_timestamp").nullable is False
    assert _column("category_price_observations", "collected_at").nullable is True
    assert _column("category_price_observations", "collected_at").server_default is not None


def test_legacy_indexes_and_constraints_are_represented_in_metadata():
    assert {
        "idx_inhabited_localities_name",
        "idx_inhabited_localities_name_bg",
        "ix_localities_name_latin",
        "idx_inhabited_localities_type",
        "idx_inhabited_localities_on_map",
    } <= _index_names("inhabited_localities")
    assert {
        "uq_products_barcode",
        "idx_products_category_name",
        "idx_products_normalized_name",
    } <= _index_names("products")
    assert {
        "ix_store_branches_locality_active",
        "idx_store_branches_city_active",
        "idx_store_branches_settlement_active",
        "idx_store_branches_retailer",
        "idx_store_branches_active",
        "uq_store_branches_source_id",
    } <= _index_names("store_branches")
    assert {
        "idx_price_observations_product_branch_time",
        "idx_price_observations_verified_time",
        "idx_price_observations_validity",
    } <= _index_names("price_observations")
    assert "price_observations_currency_check" in _check_names("price_observations")
    assert "user_submissions_submission_type_check" in _check_names("user_submissions")


def test_alembic_histories_are_separately_selectable():
    root = Path(__file__).resolve().parents[1]
    config = Config(str(root / "alembic.ini"))
    config.set_main_option("script_location", str(root / "migrations"))
    script = ScriptDirectory.from_config(config)

    heads = {revision.revision: revision for revision in script.get_revisions("heads")}
    assert set(heads) == {
        "0017_retailer_working_hours",
        "1001_legacy_price_provenance",
    }
    assert script.get_revision("0016_alternative_fuel_stations").down_revision == "0015_fresh_schema_contract"
    assert script.get_revision("0017_retailer_working_hours").down_revision == "0016_alternative_fuel_stations"
    assert script.get_revision("1001_legacy_price_provenance").down_revision == "1000_legacy_flyway_v6_baseline"
    assert set(script.get_revision("0001_initial").branch_labels) == {"fresh"}
    assert set(script.get_revision("1000_legacy_flyway_v6_baseline").branch_labels) == {"legacy"}


def test_fresh_timestamp_migration_does_not_invent_observation_dates():
    root = Path(__file__).resolve().parents[1]
    migration = (
        root / "migrations/versions/0013_price_timestamp_provenance.py"
    ).read_text(encoding="utf-8")
    assert '_add_timestamp("current_prices", "observed_at")' in migration
    assert '_add_timestamp("price_cache", "observed_at")' in migration
    assert '_add_timestamp("price_observations", "observed_at")' in migration
    assert '_add_timestamp("current_prices", "collected_at", default_now=True)' in migration
    assert '_add_timestamp("price_cache", "collected_at", default_now=True)' in migration
    assert '_add_timestamp("price_observations", "collected_at", default_now=True)' in migration
