from copy import deepcopy
from datetime import datetime, timedelta, timezone
import importlib.util
from pathlib import Path

import pytest


SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "collect_karai_fuel_offers.py"
SPEC = importlib.util.spec_from_file_location("karai_fuel_offers", SCRIPT)
karai = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(karai)


def sample_data():
    return {
        "date": "2026-12-21",
        "fetchedAt": "2026-12-21T08:00:00+02:00",
        "source": "live",
        "currency": "EUR",
        "providers": [
            {"logoKey": "eko", "a95": "1.45", "diesel": "1.70", "lpg": "0.77", "methane": "2.10"},
            {"logoKey": "lukoil", "a95": None, "diesel": "1.68", "lpg": "0.76", "methane": None},
            {"logoKey": "unmapped-chain", "a95": "1.20", "diesel": "1.30", "lpg": "0.50", "methane": None},
        ],
    }


def test_karai_live_prices_preserve_supported_units_and_skip_nulls():
    now = datetime(2026, 12, 21, 6, 10, tzinfo=timezone.utc)
    rows, observed = karai.offers(sample_data(), now)
    assert observed.isoformat() == "2026-12-21T08:00:00+02:00"
    assert {(row["retailer"], row["fuel"], row["price"]) for row in rows} == {
        ("eko", "petrol", "1.45"),
        ("eko", "diesel", "1.70"),
        ("eko", "lpg", "0.77"),
        ("lukoil", "diesel", "1.68"),
        ("lukoil", "lpg", "0.76"),
    }
    assert all(row["price"] != "0" for row in rows)
    assert all(row["fuel"] != "methane" for row in rows)


def test_karai_sql_attributes_source_and_records_collection_separately():
    now = datetime(2026, 12, 21, 6, 10, tzinfo=timezone.utc)
    rows, observed = karai.offers(sample_data(), now)
    sql = karai.render(rows, observed)
    assert karai.ATTRIBUTION in sql
    assert "karai-chain-index" in sql
    assert "observed_at,collected_at,verified_at" in sql
    assert "observed,now(),now(),publisher,expires" in sql
    assert (observed + timedelta(hours=24)).isoformat() in sql


@pytest.mark.parametrize("mutate", [
    lambda data: data.update(source="fallback"),
    lambda data: data["providers"][0].update(a95="0"),
    lambda data: data["providers"][0].update(a95="1.234"),
    lambda data: data["providers"].append(data["providers"][0].copy()),
    lambda data: data.update(date="2026-12-20"),
])
def test_karai_rejects_fallback_invalid_duplicate_or_mismatched_data(mutate):
    data = sample_data()
    mutate(data)
    now = datetime(2026, 12, 21, 6, 10, tzinfo=timezone.utc)
    with pytest.raises(ValueError):
        karai.offers(data, now)


def test_karai_rejects_data_older_than_24_hours():
    now = datetime(2026, 12, 23, 6, 10, tzinfo=timezone.utc)
    with pytest.raises(ValueError):
        karai.offers(sample_data(), now)
