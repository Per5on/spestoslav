#!/usr/bin/env python3
"""Load the kolkostruva.bg daily open-data ZIP into PostgreSQL as category-level retailer prices.

Usage:  python scripts/load_kolkostruva_prices.py 2026-12-01.zip [--catalogue data/groceries/essential-1000.json]
                                                  [--database-url URL] [--dry-run]

The ZIP holds one CSV per retail chain (UTF-8 with BOM):
    settlement | store | product | retailer product code | basket category | shelf price | promo price   (EUR)
Steps: (1) map basket category numbers to the app's category labels by joining Burlex's product codes with the
catalogue, (2) keep the lowest shelf and promo price per retailer, settlement and category, (3) upsert the rows.
Every retailer represented in the import must exist in catalog_retailers; otherwise the import is rejected before
any writes. Rows for categories without a known label are excluded during aggregation. A row is never replaced by
data from an older file. Nothing is invented.
"""

import argparse
import csv
import io
import json
import os
import re
import sys
import zipfile
from collections import Counter, defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

import psycopg

csv.field_size_limit(10**7)

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CATALOGUE = ROOT / "data/groceries/essential-1000.json"
BURLEX_PREFIX = "бурлекс"
# Chain file-name prefix (lower case) -> app retailer_code. Two Fantastico legal entities share one code.
RETAILERS = (
    ("билла", "billa"), ("кауфланд", "kaufland"), ("лидл", "lidl"), ("фантастико", "fantastico"),
    ("t market", "t_market"), ("метро", "metro"), ("бурлекс", "burlex"), ("bulmag", "bulmag"),
    ("hit-max", "hit_max"), ("промаркет", "promarket"), ("класико", "klasiko"),
)
DATE = re.compile(r"(\d{4}-\d{2}-\d{2})")
UPSERT_CATEGORY = """INSERT INTO kolkostruva_categories (category_code, label) VALUES (%s, %s)
    ON CONFLICT (category_code) DO UPDATE SET label = EXCLUDED.label"""
UPSERT_PRICE = """INSERT INTO category_price_observations
    (retailer_code, ekatte_code, category_code, price_eur, promo_price_eur, item_count, observed_on)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    ON CONFLICT (retailer_code, ekatte_code, category_code) DO UPDATE SET
        price_eur = EXCLUDED.price_eur, promo_price_eur = EXCLUDED.promo_price_eur,
        item_count = EXCLUDED.item_count, observed_on = EXCLUDED.observed_on,
        collected_at = now(), source = 'kolkostruva.bg'
    WHERE category_price_observations.observed_on <= EXCLUDED.observed_on"""


def csv_rows(archive, member):
    with archive.open(member) as raw:
        for row in csv.reader(io.TextIOWrapper(raw, encoding="utf-8-sig", newline="")):
            if len(row) >= 7 and not row[0].startswith("Населено"):
                yield row


def csv_members(archive):
    return [name for name in archive.namelist() if name.lower().endswith(".csv")]


def retailer_code(member):
    name = member.rsplit("/", 1)[-1].lower()
    if name == "минимарт (бгк ад)_207064349.csv":
        return "mini_mart"
    return next((code for prefix, code in RETAILERS if name.startswith(prefix)), None)


def price(value):
    try:
        number = Decimal(value.strip().replace(",", "."))
    except (InvalidOperation, AttributeError):
        return None
    return number if number > 0 else None


def settlement_code(value):
    """EKATTE codes have 5 digits; some chains drop the leading zeros (7702 is 07702), some add one."""
    code = value.strip()
    if not code.isdigit():
        return None
    code = str(int(code)).zfill(5)
    return code if len(code) == 5 else None


def category_map(archive, catalogue_path):
    """Return {category_number: label}; only labels and numbers that match one-to-one are kept."""
    burlex = next((m for m in csv_members(archive) if m.rsplit("/", 1)[-1].lower().startswith(BURLEX_PREFIX)), None)
    if burlex is None:
        raise ValueError("The ZIP has no Burlex file, so categories cannot be mapped.")
    seen = defaultdict(Counter)
    for row in csv_rows(archive, burlex):
        seen[row[3].strip()][row[4].strip()] += 1
    number_of = {code: counts.most_common(1)[0][0] for code, counts in seen.items()}
    labels = defaultdict(set)
    for product in json.load(open(catalogue_path, encoding="utf-8"))["products"]:
        label, code = product.get("source_category"), str(product.get("source_product_code"))
        if label and code in number_of:
            labels[label].add(number_of[code])
    numbers = defaultdict(set)
    for label, found in labels.items():
        if len(found) == 1:
            numbers[next(iter(found))].add(label)
    return {int(number): next(iter(found)) for number, found in numbers.items() if len(found) == 1}


def aggregate(archive, categories):
    """Return (rows, stats); rows are (retailer, settlement, category, lowest, lowest promo or None, items)."""
    cells = defaultdict(lambda: [None, None, 0])
    stats = Counter()
    for member in csv_members(archive):
        code = retailer_code(member)
        if code is None:
            stats["files_for_unlisted_chains"] += 1
            continue
        for row in csv_rows(archive, member):
            stats["source_rows"] += 1
            category = int(row[4]) if row[4].strip().isdigit() else None
            place = settlement_code(row[0])
            shelf = price(row[5])
            if category not in categories:
                stats["rows_in_unmapped_categories"] += 1
            elif place is None:
                stats["rows_with_bad_settlement"] += 1
            elif shelf is None:
                stats["rows_with_bad_price"] += 1
            else:
                cell = cells[(code, place, category)]
                cell[0] = shelf if cell[0] is None else min(cell[0], shelf)
                promo = price(row[6]) if row[6].strip() else None
                if promo is not None:
                    cell[1] = promo if cell[1] is None else min(cell[1], promo)
                cell[2] += 1
    rows = [(r, s, c, lo, promo, n) for (r, s, c), (lo, promo, n) in sorted(cells.items())]
    return rows, stats


def validate_retailers(conn, rows):
    """Reject the import if any source retailer is absent from the app's retailer registry."""
    with conn.cursor() as cur:
        cur.execute("SELECT code FROM catalog_retailers")
        known = {code for (code,) in cur.fetchall()}
    unknown = Counter(r[0] for r in rows if r[0] not in known)
    if unknown:
        details = ", ".join(f"{code}: {count}" for code, count in sorted(unknown.items()))
        raise ValueError(f"Import rejected; retailers missing from catalog_retailers: {details}")


def load(conn, categories, rows, observed_on):
    """Validate first, then write both tables within the caller's transaction."""
    validate_retailers(conn, rows)
    with conn.cursor() as cur:
        cur.executemany(UPSERT_CATEGORY, sorted(categories.items()))
        cur.executemany(UPSERT_PRICE, [(*r, observed_on) for r in rows])
        cur.execute("SELECT count(*) FROM category_price_observations WHERE observed_on = %s", (observed_on,))
        (current,) = cur.fetchone()
    return len(rows), current


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("archive")
    parser.add_argument("--catalogue", default=str(DEFAULT_CATALOGUE))
    parser.add_argument("--database-url", default=os.getenv("DATABASE_URL"))
    parser.add_argument("--dry-run", action="store_true", help="validate the archive and, when DATABASE_URL is set, the retailer registry; do not write to the database")
    args = parser.parse_args(argv)
    found = DATE.search(Path(args.archive).name)
    if not found:
        sys.exit("The ZIP file name must contain its date, for example 2026-12-01.zip.")
    observed_on = found.group(1)
    with zipfile.ZipFile(args.archive) as archive:
        categories = category_map(archive, args.catalogue)
        rows, stats = aggregate(archive, categories)
    if not categories or not rows:
        sys.exit("Nothing usable was found in the file; the database was not touched.")
    print(f"{observed_on}: {len(categories)} categories, {len(rows)} retailer/settlement/category prices "
          f"from {stats['source_rows']} rows ({stats['rows_in_unmapped_categories']} in unmapped categories, "
          f"{stats['rows_with_bad_price']} with a bad price, {stats['rows_with_bad_settlement']} with an unusable "
          f"settlement code, {stats['files_for_unlisted_chains']} chain files skipped)")
    if args.dry_run:
        if args.database_url:
            try:
                with psycopg.connect(args.database_url.replace("postgresql+psycopg://", "postgresql://")) as conn:
                    validate_retailers(conn, rows)
            except ValueError as exc:
                sys.exit(str(exc))
            print("Dry run passed: archive and retailer registry validated; no database writes.")
        else:
            print("Archive-only dry run passed; retailer registry was not checked (DATABASE_URL not set).")
        return
    if not args.database_url:
        sys.exit("Set DATABASE_URL or pass --database-url (or use --dry-run).")
    try:
        with psycopg.connect(args.database_url.replace("postgresql+psycopg://", "postgresql://")) as conn:
            written, current = load(conn, categories, rows, observed_on)
    except ValueError as exc:
        sys.exit(str(exc))
    print(f"Wrote {written} prices; {current} rows now carry {observed_on}.")


if __name__ == "__main__":
    main()
