#!/usr/bin/env python3
"""Validate and explicitly publish manually transcribed price observations.

This tool never visits source websites. Operators must read the source and enter
its displayed price, source URL, optional source observation timestamp, and validity end in JSON.
Without --apply it performs validation only and never connects to a database.
"""

import argparse
from datetime import datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation
import json
import os
from pathlib import Path
import re
from urllib.parse import urlsplit
from uuid import UUID

CATEGORIES = {"groceries", "technology", "fuel"}
REQUIRED = {
    "category_code", "product_id", "retailer_code", "price_eur",
    "source_reference", "observed_at", "valid_until",
}
MAX_VALIDITY = {
    "fuel": timedelta(hours=24),
    "groceries": timedelta(days=31),
    "technology": timedelta(days=31),
}

PUBLISH_SQL = """
WITH input_rows AS (
    SELECT * FROM jsonb_to_recordset(%s::jsonb) AS x(
        category_code text, product_id uuid, retailer_code text,
        price_eur numeric, source_reference text,
        observed_at timestamptz, valid_until timestamptz
    )
), matched AS (
    SELECT i.*
    FROM input_rows i
    JOIN products p
      ON p.id = i.product_id AND p.category_code = i.category_code AND p.active
    JOIN catalog_retailers r
      ON r.code = i.retailer_code
     AND r.category_code = i.category_code AND r.active
    WHERE (i.observed_at IS NULL OR i.observed_at <= now()) AND i.valid_until > now()
), inserted AS (
    INSERT INTO national_offers
      (id, product_id, retailer_code, price_eur, source_reference,
       observed_at, collected_at, verified_at, verified_by, valid_until)
    SELECT
      md5(concat_ws('|', 'manual-entry', product_id::text, retailer_code,
                    source_reference, price_eur::text, observed_at::text))::uuid,
      product_id, retailer_code, price_eur, source_reference,
      observed_at, now(), now(), 'manual-entry', valid_until
    FROM matched
    ON CONFLICT (id) DO NOTHING
    RETURNING 1
)
SELECT
  (SELECT count(*) FROM input_rows),
  (SELECT count(*) FROM matched),
  (SELECT count(*) FROM inserted)
"""


def parse_timestamp(value, field):
    if not isinstance(value, str):
        raise ValueError(f"{field} must be an ISO-8601 string")
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError(f"{field} is not valid ISO-8601") from exc
    if parsed.utcoffset() is None:
        raise ValueError(f"{field} must include a timezone")
    return parsed.astimezone(timezone.utc)


def load_batch(path, now=None):
    now = now or datetime.now(timezone.utc)
    if now.utcoffset() is None:
        raise ValueError("now must be timezone-aware")
    try:
        payload = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError("Cannot read manual price JSON") from exc
    if not isinstance(payload, list) or not payload:
        raise ValueError("Manual price batch must be a non-empty JSON array")

    rows, seen = [], set()
    for number, item in enumerate(payload, 1):
        if not isinstance(item, dict) or set(item) != REQUIRED:
            raise ValueError(f"Row {number} must contain exactly: {', '.join(sorted(REQUIRED))}")
        category = item["category_code"]
        if not isinstance(category, str) or category not in CATEGORIES:
            raise ValueError(f"Row {number}: unsupported category")
        try:
            product_id = str(UUID(item["product_id"]))
        except (ValueError, TypeError, AttributeError) as exc:
            raise ValueError(f"Row {number}: invalid product_id") from exc
        retailer = item["retailer_code"]
        if not isinstance(retailer, str) or not re.fullmatch(r"[a-z0-9_-]{2,40}", retailer):
            raise ValueError(f"Row {number}: invalid retailer_code")
        try:
            price = Decimal(str(item["price_eur"]))
        except (InvalidOperation, ValueError) as exc:
            raise ValueError(f"Row {number}: invalid price_eur") from exc
        if not price.is_finite() or not 0 < price <= 100000 or price.as_tuple().exponent < -2:
            raise ValueError(f"Row {number}: price must be positive with at most 2 decimals")
        source = item["source_reference"]
        parsed_url = urlsplit(source) if isinstance(source, str) else None
        if not parsed_url or parsed_url.scheme != "https" or not parsed_url.hostname or parsed_url.username or parsed_url.password:
            raise ValueError(f"Row {number}: source_reference must be an HTTPS URL")
        observed = (
            parse_timestamp(item["observed_at"], "observed_at")
            if item["observed_at"] is not None else None
        )
        expiry = parse_timestamp(item["valid_until"], "valid_until")
        current = now.astimezone(timezone.utc)
        validity_start = observed or current
        if (observed is not None and observed > current) or expiry <= current or expiry <= validity_start:
            raise ValueError(f"Row {number}: observation/expiry window is invalid")
        if expiry - validity_start > MAX_VALIDITY[category]:
            raise ValueError(f"Row {number}: validity exceeds category limit")
        key = (category, product_id, retailer, source, str(price), observed.isoformat() if observed else None)
        if key in seen:
            raise ValueError(f"Row {number}: duplicate observation")
        seen.add(key)
        rows.append({
            "category_code": category,
            "product_id": product_id,
            "retailer_code": retailer,
            "price_eur": str(price),
            "source_reference": source,
            "observed_at": observed.isoformat() if observed else None,
            "valid_until": expiry.isoformat(),
        })
    return rows


def publish_batch(database_url, rows):
    import psycopg

    with psycopg.connect(database_url, connect_timeout=8) as connection:
        with connection.cursor() as cursor:
            cursor.execute("SET LOCAL statement_timeout = '40s'")
            cursor.execute("SET LOCAL lock_timeout = '5s'")
            cursor.execute(PUBLISH_SQL, (json.dumps(rows),))
            received, matched, inserted = cursor.fetchone()
            if received != len(rows) or matched != received:
                raise ValueError(
                    f"Refusing partial import: {matched} of {received} rows matched "
                    "an active product and retailer in the same category"
                )
    return {"received": received, "matched": matched, "inserted": inserted}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Manually transcribed JSON batch")
    parser.add_argument("--apply", action="store_true", help="Write to the publisher database")
    args = parser.parse_args()
    rows = load_batch(args.input)
    categories = sorted({row["category_code"] for row in rows})
    if not args.apply:
        print(json.dumps({
            "ok": True, "mode": "validation_only", "rows": len(rows),
            "categories": categories, "database_write": "not_attempted",
        }, ensure_ascii=False, indent=2))
        return 0

    approved = set(os.getenv("PRICE_REUSE_APPROVED_CATEGORIES", "").split())
    database_url = os.getenv("PRICE_PUBLISH_DATABASE_URL")
    if not database_url or not set(categories) <= approved:
        parser.error("Apply requires PRICE_PUBLISH_DATABASE_URL and category approvals")
    result = publish_batch(database_url, rows)
    print(json.dumps({"ok": True, "mode": "applied", **result}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
