"""Validation tests for manually transcribed price batches."""

from datetime import datetime, timedelta, timezone
import importlib.util
import json
from pathlib import Path
import uuid

MODULE_PATH = Path(__file__).resolve().parents[2] / "scripts" / "import_manual_prices.py"
SPEC = importlib.util.spec_from_file_location("import_manual_prices", MODULE_PATH)
manual = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(manual)


def row(now=None):
    now = now or datetime.now(timezone.utc)
    return {
        "category_code": "fuel",
        "product_id": str(uuid.uuid4()),
        "retailer_code": "eko",
        "price_eur": "1.45",
        "source_reference": "https://bg.fuelo.net/prices/date/2026-12-20",
        "observed_at": (now - timedelta(hours=1)).isoformat(),
        "valid_until": (now + timedelta(hours=23)).isoformat(),
    }


def write(tmp_path, rows):
    path = tmp_path / "batch.json"
    path.write_text(json.dumps(rows), encoding="utf-8")
    return path


def test_manual_batch_validates_without_database_access(tmp_path):
    now = datetime.now(timezone.utc)
    rows = manual.load_batch(write(tmp_path, [row(now)]), now=now)
    assert len(rows) == 1
    assert rows[0]["price_eur"] == "1.45"
    assert rows[0]["retailer_code"] == "eko"


def test_manual_batch_allows_unknown_source_observation_but_records_collection(tmp_path):
    now = datetime.now(timezone.utc)
    value = row(now)
    value["observed_at"] = None
    rows = manual.load_batch(write(tmp_path, [value]), now=now)
    assert rows[0]["observed_at"] is None
    assert "observed_at, collected_at, verified_at" in manual.PUBLISH_SQL
    assert "i.observed_at IS NULL OR i.observed_at <= now()" in manual.PUBLISH_SQL


def test_manual_batch_rejects_non_https_source(tmp_path):
    value = row()
    value["source_reference"] = "http://example.com/price"
    try:
        manual.load_batch(write(tmp_path, [value]))
    except ValueError as exc:
        assert "HTTPS" in str(exc)
    else:
        raise AssertionError("Expected HTTP source to be rejected")


def test_manual_batch_rejects_naive_timestamps(tmp_path):
    value = row()
    value["observed_at"] = "2026-12-20T08:00:00"
    try:
        manual.load_batch(write(tmp_path, [value]))
    except ValueError as exc:
        assert "timezone" in str(exc)
    else:
        raise AssertionError("Expected naive timestamp to be rejected")


def test_manual_fuel_batch_rejects_more_than_24_hours(tmp_path):
    now = datetime.now(timezone.utc)
    value = row(now)
    value["valid_until"] = (now + timedelta(hours=25)).isoformat()
    try:
        manual.load_batch(write(tmp_path, [value]), now=now)
    except ValueError as exc:
        assert "validity exceeds" in str(exc)
    else:
        raise AssertionError("Expected excessive fuel validity to be rejected")


def test_manual_batch_rejects_duplicate_observations(tmp_path):
    value = row()
    try:
        manual.load_batch(write(tmp_path, [value, value]))
    except ValueError as exc:
        assert "duplicate" in str(exc)
    else:
        raise AssertionError("Expected duplicate observation to be rejected")


def test_first_manual_grocery_batch_is_well_formed_and_time_bounded():
    batch = Path(__file__).resolve().parents[2] / "data" / "manual-price-batch-2026-12-20.json"
    now = datetime.fromisoformat("2026-12-20T18:21:00+02:00")
    rows = manual.load_batch(batch, now=now)
    assert len(rows) == 2
    by_product = {row["product_id"]: row for row in rows}
    cheese = by_product["47c0bd3a-e991-5230-9ec7-7a2212202951"]
    yogurt = by_product["697e81d6-19d5-5cd7-9ce8-24e55e188a8f"]
    assert cheese["category_code"] == yogurt["category_code"] == "groceries"
    assert cheese["retailer_code"] == yogurt["retailer_code"] == "t_market"
    assert cheese["price_eur"] == "4.60"
    assert yogurt["price_eur"] == "0.87"
    assert cheese["observed_at"] == "2026-12-20T16:20:45+00:00"
    assert yogurt["observed_at"] == "2026-12-20T16:20:45+00:00"
    assert cheese["valid_until"] == yogurt["valid_until"] == "2026-12-21T21:59:59+00:00"
