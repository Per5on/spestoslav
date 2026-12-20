#!/usr/bin/env python3
"""Collect reviewed price feeds into a durable cache and optionally publish them."""

import argparse
import csv
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo
import json
import os
from pathlib import Path
import sqlite3

import httpx
import psycopg

from check_daily_prices import attempt, product_offers
import collect_karai_fuel_offers as karai
import fuelo_daily
import collect_techmart_offers as techmart
from verify_price_coverage import publication_key, read

CATEGORIES = ("groceries", "technology", "fuel")
DATA = Path(__file__).resolve().parents[1] / "data"
TABLE = """CREATE TABLE IF NOT EXISTS price_observations (
    category TEXT NOT NULL, source_url TEXT NOT NULL, retailer TEXT NOT NULL,
    locality TEXT NOT NULL, store_address TEXT NOT NULL, product_key TEXT NOT NULL,
    price_eur TEXT NOT NULL, observed_at TEXT NOT NULL, valid_until TEXT NOT NULL,
    price_scope TEXT NOT NULL,
    PRIMARY KEY (category, retailer, locality, store_address, product_key, observed_at, source_url, price_scope)
) WITHOUT ROWID"""
PRICE_INDEX = "CREATE INDEX IF NOT EXISTS price_validity ON price_observations(category, valid_until)"
UNEXPIRED_VIEW = """CREATE VIEW IF NOT EXISTS unexpired_observations AS
    SELECT * FROM price_observations
    WHERE julianday(observed_at) <= julianday('now')
      AND julianday(valid_until) > julianday('now')"""


@dataclass
class Batch:
    category: str
    rows: list
    statement: str
    checks: dict | None = None


def combine_fuel_sources(feed, secondary, now):
    """Use a licensed Fuelo chain export and use KARAI only for missing pairs."""
    observed = datetime.fromisoformat(feed["observed_at"])
    if feed["currency"] != "EUR" or feed["unit"] != "L" or observed.utcoffset() is None or not (
        now - timedelta(hours=24) < observed <= now
    ):
        raise ValueError("Invalid or expired Fuelo chain export")
    date = observed.astimezone(ZoneInfo("Europe/Sofia")).date()
    source = f"https://bg.fuelo.net/prices/date/{date}"
    backup = {(row["retailer"], row["fuel"]): row for row in secondary}
    primary = {}
    checks = {"matched": 0, "different": 0, "no_secondary": 0}
    allowed_fuels = {*karai.FUELS.values(), "petrol98", "dieselPlus"}
    if not feed["prices"]:
        raise ValueError("Fuelo chain export has no prices")
    for row in feed["prices"]:
        key = (row["retailer"], row["fuel"])
        if key in primary or key[0] not in karai.RETAILERS or key[1] not in allowed_fuels:
            raise ValueError("Invalid or duplicate Fuelo chain and fuel")
        try:
            amount = Decimal(str(row["price"]))
        except InvalidOperation as exc:
            raise ValueError("Invalid Fuelo price") from exc
        if not amount.is_finite() or not 0 < amount <= 10 or amount.as_tuple().exponent < -2:
            raise ValueError("Invalid Fuelo price")
        other = backup.pop(key, None)
        status = "no_secondary" if other is None else "matched" if amount == Decimal(other["price"]) else "different"
        checks[status] += 1
        primary[key] = {
            "retailer": key[0], "fuel": key[1], "price": str(amount), "source": source,
            "observed": observed.isoformat(), "expires": (observed + timedelta(hours=24)).isoformat(),
            "publisher": "fuelo-chain-reference",
        }
    return [*primary.values(), *backup.values()], checks


def render_product_offers(category, rows):
    identity_table, catalogue_source = {
        "groceries": ("grocery_catalog_identities", "burlex-public-basket"),
        "technology": ("technology_catalog_identities", "TECHMART_PUBLIC_CATALOG"),
    }[category]
    payload = json.dumps(rows)
    if not rows or "$storefront$" in payload:
        raise ValueError("No usable online offers or invalid SQL delimiter")
    return f"""WITH offers AS (
  SELECT * FROM jsonb_to_recordset($storefront${payload}$storefront$::jsonb)
    AS o(code text, retailer text, url text, price numeric, observed timestamptz, expires timestamptz, gtin text)
), barcode_candidates AS (
  SELECT DISTINCT i.product_id,o.gtin
  FROM offers o
  JOIN technology_catalog_identities i
    ON i.source='TECHMART_PUBLIC_CATALOG'
    AND i.source_product_code=o.code AND i.source_url=o.url
  JOIN products p ON p.id=i.product_id AND p.active AND p.category_code='technology'
  WHERE o.retailer='techmart' AND o.gtin IS NOT NULL
), unique_barcodes AS (
  SELECT c.product_id,c.gtin
  FROM barcode_candidates c
  WHERE (
    SELECT count(DISTINCT other.product_id)
    FROM barcode_candidates other WHERE other.gtin=c.gtin
  ) = 1
  AND NOT EXISTS (
    SELECT 1 FROM product_barcodes pb WHERE pb.barcode=c.gtin
  )
  AND NOT EXISTS (
    SELECT 1 FROM products p WHERE p.barcode=c.gtin
  )
), barcode_inserted AS (
  INSERT INTO product_barcodes (id,product_id,barcode,source,verified)
  SELECT md5(concat_ws('|','techmart-gtin',product_id::text,gtin))::uuid,
    product_id,gtin,'TECHMART_JSONLD',TRUE
  FROM unique_barcodes
  ON CONFLICT (barcode) DO NOTHING
  RETURNING product_id,barcode
), matched AS (
  SELECT md5(concat_ws('|',r.code,'online',p.id,o.observed::text))::uuid AS id,
    p.id AS product_id,r.code,o.price,o.url,o.observed,o.expires
  FROM offers o
  JOIN catalog_retailers r
    ON r.code=o.retailer AND r.active AND r.category_code='{category}'
  JOIN products p ON p.active AND p.category_code='{category}' AND (
    (o.retailer='techmart' AND EXISTS (
      SELECT 1 FROM technology_catalog_identities i
      WHERE i.source='TECHMART_PUBLIC_CATALOG'
        AND i.source_product_code=o.code AND i.source_url=o.url
        AND i.product_id=p.id
    ))
    OR (o.gtin IS NOT NULL AND (
      p.barcode=o.gtin
      OR EXISTS (
        SELECT 1 FROM product_barcodes pb
        WHERE pb.product_id=p.id AND pb.barcode=o.gtin AND pb.verified IS TRUE
      )
      OR EXISTS (
        SELECT 1 FROM barcode_inserted bi
        WHERE bi.product_id=p.id AND bi.barcode=o.gtin
      )
    ) AND (
      SELECT count(DISTINCT p2.id)
      FROM products p2
      WHERE p2.active AND p2.category_code='{category}'
        AND (
          p2.barcode=o.gtin
          OR EXISTS (
            SELECT 1 FROM product_barcodes pb2
            WHERE pb2.product_id=p2.id AND pb2.barcode=o.gtin
              AND pb2.verified IS TRUE
          )
          OR EXISTS (
            SELECT 1 FROM barcode_inserted bi2
            WHERE bi2.product_id=p2.id AND bi2.barcode=o.gtin
          )
        )
    ) = 1)
    OR (o.gtin IS NULL AND EXISTS (
      SELECT 1 FROM {identity_table} i
      WHERE i.source='{catalogue_source}' AND i.source_product_code=o.code
        AND i.product_id=p.id
        AND (o.retailer <> 'techmart' OR i.source_url=o.url)
    ))
  )
  WHERE o.observed <= now() AND now() < o.expires
), inserted AS (
  INSERT INTO national_offers
    (id,product_id,retailer_code,price_eur,source_reference,observed_at,verified_at,verified_by,valid_until)
  SELECT id,product_id,code,price,url,observed,now(),code || '-public-jsonld',expires
  FROM matched ON CONFLICT (id) DO NOTHING RETURNING 1
)
SELECT (SELECT count(*) FROM matched) AS matched, count(*) AS published FROM inserted;"""


def collect_batches(category, client, failed_sku, fuelo_feed=None):
    if category in ("groceries", "technology"):
        rows = list(product_offers(category, client, failed_sku))
        yield Batch(category, [
            (category, row["url"], row["retailer"], "", "", row["code"], row["price"],
             row["observed"], row["expires"], "NATIONAL_ONLINE")
            for row in rows
        ], render_product_offers(category, rows))
    else:
        secondary = attempt(lambda: read_karai(client))
        now = datetime.now(timezone.utc)
        if not secondary["ok"] and fuelo_feed is None:
            raise ValueError("No usable fuel source")
        rows = secondary.get("rows", [])
        observed = secondary.get("observed", now)
        checks = None
        if fuelo_feed is not None:
            rows, checks = combine_fuel_sources(fuelo_feed, rows, now)
        expiry = observed + timedelta(hours=24)
        yield Batch(category, [
            (category, row.get("source", karai.ATTRIBUTION), row["retailer"], "", "", row["fuel"], row["price"],
             row.get("observed", observed.isoformat()), row.get("expires", expiry.isoformat()), "NATIONAL_ONLINE")
            for row in rows
        ], karai.render(rows, observed, summary=True), checks=checks)


def read_karai(client):
    response = client.get(karai.API)
    response.raise_for_status()
    rows, observed = karai.offers(response.json(), datetime.now(timezone.utc))
    return {"rows": rows, "observed": observed}


def cache_batches(path, batches):
    path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(path) as cache:
        cache.execute("BEGIN IMMEDIATE")
        columns = cache.execute("PRAGMA table_info(price_observations)").fetchall()
        old_key = columns and not any(row[1] == "source_url" and row[5] for row in columns)
        if old_key:
            cache.execute("DROP VIEW IF EXISTS unexpired_observations")
            cache.execute("ALTER TABLE price_observations RENAME TO previous_price_observations")
        cache.execute(TABLE)
        if old_key:
            cache.execute("INSERT INTO price_observations SELECT * FROM previous_price_observations")
            cache.execute("DROP TABLE previous_price_observations")
        cache.execute(PRICE_INDEX)
        cache.execute(UNEXPIRED_VIEW)
        cache.executemany(
            """INSERT INTO price_observations VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
               ON CONFLICT DO NOTHING""",
            (row for batch in batches for row in batch.rows),
        )


def add_reference_data(path):
    products = []
    for category, file in (
        ("groceries", "groceries/essential-1000.json"),
        ("technology", "technology/essential-1000.json"),
        ("fuel", "fuel/types.json"),
    ):
        for row in json.loads((DATA / file).read_text())["products"]:
            products.append((
                category, row.get("source_product_code") or row["code"],
                row.get("name") or row["name_bg"],
            ))
    with (DATA / "store_branches_seed.csv").open(newline="") as stream:
        branches = [
            tuple(row[key] for key in (
                "category_code", "retailer_code", "branch_name", "city", "municipality",
                "region", "address", "source_url", "source_checked_at",
            ))
            for row in csv.DictReader(stream)
        ]
    with sqlite3.connect(path) as cache:
        cache.executescript("""
            CREATE TABLE IF NOT EXISTS catalogue (
                category TEXT, product_key TEXT, product_name TEXT,
                PRIMARY KEY (category, product_key)
            ) WITHOUT ROWID;
            CREATE TABLE IF NOT EXISTS directory (
                category TEXT, retailer TEXT, branch_name TEXT, locality TEXT,
                municipality TEXT, region TEXT, address TEXT, source_url TEXT, source_checked_at TEXT,
                PRIMARY KEY (category, retailer, locality, municipality, region, address, branch_name)
            ) WITHOUT ROWID;
        """)
        cache.executemany("INSERT OR IGNORE INTO catalogue VALUES (?, ?, ?)", products)
        cache.executemany("INSERT OR IGNORE INTO directory VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", branches)



class PublicationError(RuntimeError):
    def __init__(self, outcome, error_type):
        self.outcome = outcome
        self.error_type = error_type
        super().__init__(error_type)


def publish_batches(database_url, batches):
    counts = []
    conn = None
    try:
        conn = psycopg.connect(database_url, connect_timeout=8)
        with conn.cursor() as cursor:
            cursor.execute("SET LOCAL statement_timeout = '40s'")
            cursor.execute("SET LOCAL lock_timeout = '5s'")
            for batch in batches:
                cursor.execute(batch.statement)
                matched, written = cursor.fetchone()
                current = matched - written
                if not matched or current + written == 0:
                    raise ValueError("No fresh catalogue matches or active published prices")
                counts.append({
                    "matched": matched,
                    "already_current": current,
                    "published": written,
                })
    except Exception as exc:
        rollback_confirmed = conn is None
        if conn is not None:
            try:
                conn.rollback()
                rollback_confirmed = True
            except Exception:
                rollback_confirmed = False
            try:
                conn.close()
            except Exception:
                pass
        outcome = "failed" if rollback_confirmed else "outcome_unknown"
        raise PublicationError(outcome, type(exc).__name__) from exc

    try:
        conn.commit()
    except Exception as exc:
        try:
            conn.close()
        except Exception:
            pass
        raise PublicationError("outcome_unknown", type(exc).__name__) from exc

    try:
        conn.close()
    except Exception:
        pass

    return counts
def check_published_feed(client, api_base, category, batches):
    expected = {
        (
            row[2], row[1], Decimal(row[6]),
            datetime.fromisoformat(row[7]), datetime.fromisoformat(row[8]),
        )
        for batch in batches for row in batch.rows
        if row[9] == "NATIONAL_ONLINE"
    }
    total = len(expected)
    if not total:
        raise ValueError("No online offers to verify")

    observations = sorted(key[3] for key in expected)
    expiries = sorted(key[4] for key in expected)
    window = {
        "observed_from": observations[0].isoformat(),
        "observed_to": observations[-1].isoformat(),
        "valid_until_from": expiries[0].isoformat(),
        "valid_until_to": expiries[-1].isoformat(),
    }

    expected_by_source = {
        key[:4]: key[4] for key in expected
    }
    verified = []
    validity_mismatches = 0

    for offset in range(0, 10000, 100):
        rows = read(
            client,
            api_base.rstrip("/") + "/api/v1/national-offers",
            category_code=category, limit=100, offset=offset,
        )
        for row in rows:
            if row["price_scope"] != "NATIONAL_ONLINE":
                continue

            _, retailer, source, price, observed = publication_key(row)
            base_key = (retailer, source, price, observed)
            if base_key not in expected_by_source:
                continue

            actual_expiry = datetime.fromisoformat(row["valid_until"])
            if actual_expiry != expected_by_source[base_key]:
                validity_mismatches += 1
                continue

            del expected_by_source[base_key]
            verified.append({
                field: row[field] for field in (
                    "product_id", "retailer_code", "source_reference",
                    "price_eur", "observed_at", "valid_until",
                )
            })

        if not expected_by_source:
            return {
                "ok": True, "expected": total, "served": total,
                "offers": verified, "window": window,
            }
        if len(rows) < 100:
            break

    return {
        "ok": False,
        "expected": total,
        "served": total - len(expected_by_source),
        "missing": len(expected_by_source),
        "validity_mismatches": validity_mismatches,
        "window": window,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--category", choices=CATEGORIES, action="append")
    parser.add_argument("--cache", required=True, type=Path)
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--catalogue-base", action="store_true")
    parser.add_argument("--sql-dir", type=Path)
    parser.add_argument("--verify-api", metavar="BASE_URL", help="Check published grocery and technology offers through the API")
    parser.add_argument("--fuelo-feed", type=Path, help="Licensed Fuelo chain averages JSON export")
    parser.add_argument("--fuelo-daily", "--fuelo-api", dest="fuelo_daily", action="store_true", help="Fetch the dated Fuelo daily chain averages")
    args = parser.parse_args()
    categories = tuple(dict.fromkeys(args.category or CATEGORIES))
    approved = set(os.getenv("PRICE_REUSE_APPROVED_CATEGORIES", "").split())
    database_url = os.getenv("PRICE_PUBLISH_DATABASE_URL")
    if args.apply and (not set(categories) <= approved or not database_url):
        parser.error("Provide a dedicated publisher database URL and approve reuse for every selected category")

    if args.verify_api:
        api_url = urlsplit(args.verify_api)
        if not args.apply or api_url.scheme not in ("http", "https") or not api_url.hostname or (
            api_url.scheme != "https" and api_url.hostname not in ("localhost", "127.0.0.1", "::1")
        ) or api_url.username or api_url.password or api_url.query or api_url.fragment:
            parser.error("API verification needs --apply and an HTTPS or loopback API base URL")

    if (args.fuelo_feed or args.fuelo_daily) and ("fuel" not in categories or (
        args.apply and os.getenv("PRICE_REUSE_FUELO_APPROVED") != "1"
    )):
        parser.error("Fuelo publication requires the fuel category and separate Fuelo reuse approval")
    if args.fuelo_daily and args.fuelo_feed:
        parser.error("--fuelo-daily cannot be combined with --fuelo-feed")

    report = {}
    with httpx.Client(timeout=25, follow_redirects=False, headers={"User-Agent": techmart.AGENT}) as client:
        for category in categories:
            failed = []
            feed = None
            api_available = None

            def collect(category=category, failed=failed):
                nonlocal feed, api_available
                if category == "fuel":
                    if args.fuelo_daily:
                        snapshot = fuelo_daily.fetch(client, datetime.now(timezone.utc))
                        feed = fuelo_daily.feed(snapshot)
                        api_available = feed is not None
                    elif args.fuelo_feed:
                        feed = json.loads(args.fuelo_feed.read_text())
                    if feed is None and not args.fuelo_feed and os.getenv("PRICE_REUSE_FUELO_APPROVED") == "1":
                        daily = attempt(lambda: {"snapshot": fuelo_daily.fetch(client, datetime.now(timezone.utc))})
                        if daily["ok"]:
                            feed = fuelo_daily.feed(daily["snapshot"])
                batches = list(collect_batches(category, client, failed.append, feed))
                return {"batches": batches}

            collection = attempt(collect)
            if not collection["ok"]:
                report[category] = {
                    "ok": False,
                    "collection": {"ok": False, "error": collection["error"]},
                    "database_write": {"status": "not_attempted"},
                    "api_verification": {
                        "status": "not_attempted" if args.verify_api else "not_requested"
                    },
                    "failed_skus": failed,
                }
                continue

            batches = collection["batches"]
            report_item = {
                "collection": {
                    "ok": True,
                    "batch_rows": [len(batch.rows) for batch in batches],
                    "failed_skus": failed,
                },
                "cache": {"ok": False},
                "database_write": {"status": "not_requested"},
                "api_verification": {"status": "not_requested"},
            }

            if category == "fuel":
                report_item["collection"]["grades"] = sorted({
                    row[5] for batch in batches for row in batch.rows
                })
                if args.fuelo_daily:
                    report_item["fuelo_daily"] = "available" if api_available else "unavailable"
                if batches and batches[0].checks is not None:
                    report_item["fuel_cross_check"] = batches[0].checks

            try:
                cache_batches(args.cache, batches)
                report_item["cache"] = {"ok": True}
            except sqlite3.Error as exc:
                report_item["cache"] = {"ok": False, "error": type(exc).__name__}

            if args.sql_dir:
                try:
                    args.sql_dir.mkdir(parents=True, exist_ok=True)
                    for i, batch in enumerate(batches, 1):
                        (args.sql_dir / f"{category}-{i}.sql").write_text(batch.statement + "\n")
                    report_item["sql_export"] = {"ok": True}
                except OSError as exc:
                    report_item["sql_export"] = {"ok": False, "error": type(exc).__name__}

            if args.apply:
                try:
                    written = publish_batches(database_url, batches)
                    report_item["database_write"] = {
                        "ok": True, "status": "committed", "counts": written,
                    }
                except PublicationError as exc:
                    report_item["database_write"] = {
                        "ok": False, "status": exc.outcome, "error": exc.error_type,
                    }
                except (sqlite3.Error, psycopg.Error, ValueError) as exc:
                    report_item["database_write"] = {
                        "ok": False, "status": "failed", "error": type(exc).__name__,
                    }

            if args.verify_api:
                api_attempt = attempt(
                    lambda category=category, batches=batches: {"result": check_published_feed(
                        client, args.verify_api, category, batches
                    )}
                )
                if api_attempt["ok"]:
                    api_result = api_attempt["result"]
                    report_item["api_verification"] = {
                        **api_result,
                        "status": "verified" if api_result.get("ok", True) else "mismatch",
                    }
                else:
                    report_item["api_verification"] = {
                        "ok": False, "status": "failed", "error": api_attempt["error"],
                    }

            stage_results = [
                report_item["collection"]["ok"],
                report_item["cache"]["ok"],
                report_item["database_write"].get("ok", True),
                report_item["api_verification"].get("ok", True),
            ]
            if "sql_export" in report_item:
                stage_results.append(report_item["sql_export"]["ok"])
            report_item["ok"] = all(stage_results)
            report[category] = report_item

    if args.catalogue_base and args.cache.is_file():
        add_reference_data(args.cache)

    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if all(item["ok"] and item.get("api_verification", {}).get("ok", True) for item in report.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
