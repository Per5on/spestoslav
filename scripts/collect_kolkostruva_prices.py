#!/usr/bin/env python3
"""Aggregate the kolkostruva.bg daily open-data ZIP into one row per retailer, settlement and basket category.

Usage:  python scripts/collect_kolkostruva_prices.py 2026-12-01.zip out.csv [--all]

Input : one CSV per retail chain (UTF-8 with BOM) with the columns
        Населено място | Търговски обект | Наименование на продукта | Код на продукта |
        Категория | Цена на дребно | Цена в промоция        (prices in EUR)
Output: retailer_code, settlement_code, category, price_min, promo_min, items, observed_date
        price_min = lowest shelf price, promo_min = lowest promotional price (empty when none).
Only retailers the app already knows are written, unless --all is given.
Nothing is invented: rows with a missing, non-numeric or non-positive price are skipped and counted.
"""
import csv
import io
import re
import sys
import zipfile
from collections import defaultdict
from decimal import Decimal, InvalidOperation

csv.field_size_limit(10**7)

# Chain file-name prefix (lower case) -> app retailer_code. Two Fantastico legal entities share one code.
RETAILERS = (
    ("билла", "billa"), ("кауфланд", "kaufland"), ("лидл", "lidl"), ("фантастико", "fantastico"),
    ("t market", "t_market"), ("метро", "metro"), ("бурлекс", "burlex"), ("bulmag", "bulmag"),
    ("hit-max", "hit_max"), ("промаркет", "promarket"), ("класико", "klasiko"),
)
DATE = re.compile(r"(\d{4}-\d{2}-\d{2})")


def retailer_code(member: str):
    name = member.rsplit("/", 1)[-1].lower()
    return next((code for prefix, code in RETAILERS if name.startswith(prefix)), None)


def price(value: str):
    try:
        number = Decimal(value.strip().replace(",", "."))
    except (InvalidOperation, AttributeError):
        return None
    return number if number > 0 else None


def aggregate(archive_path: str, keep_all: bool = False):
    """Return (rows, stats). rows are dicts ready for csv.DictWriter."""
    found = DATE.search(archive_path.rsplit("/", 1)[-1])
    observed = found.group(1) if found else ""
    cells = defaultdict(lambda: [None, None, 0])      # (retailer, settlement, category) -> [min, promo_min, n]
    stats = {"files": 0, "rows": 0, "skipped_price": 0, "skipped_chain": 0}
    with zipfile.ZipFile(archive_path) as archive:
        for member in archive.namelist():
            if not member.lower().endswith(".csv"):
                continue
            code = retailer_code(member) or (member.rsplit("/", 1)[-1].rsplit("_", 1)[0] if keep_all else None)
            if code is None:
                stats["skipped_chain"] += 1
                continue
            stats["files"] += 1
            with archive.open(member) as raw:
                for row in csv.reader(io.TextIOWrapper(raw, encoding="utf-8-sig", newline="")):
                    if len(row) < 7 or row[0].startswith("Населено"):
                        continue
                    stats["rows"] += 1
                    shelf = price(row[5])
                    if shelf is None:
                        stats["skipped_price"] += 1
                        continue
                    cell = cells[(code, row[0].strip(), row[4].strip())]
                    cell[0] = shelf if cell[0] is None else min(cell[0], shelf)
                    promo = price(row[6]) if row[6].strip() else None
                    if promo is not None:
                        cell[1] = promo if cell[1] is None else min(cell[1], promo)
                    cell[2] += 1
    rows = [
        {"retailer_code": r, "settlement_code": s, "category": c, "price_min": f"{lo:.2f}",
         "promo_min": "" if promo is None else f"{promo:.2f}", "items": n, "observed_date": observed}
        for (r, s, c), (lo, promo, n) in sorted(cells.items())
    ]
    return rows, stats


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    if len(args) != 2:
        sys.exit(__doc__)
    rows, stats = aggregate(args[0], keep_all="--all" in argv)
    if not rows:
        sys.exit("No usable price rows found; nothing written.")
    with open(args[1], "w", encoding="utf-8", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"{stats['files']} chain files, {stats['rows']} source rows -> {len(rows)} aggregated rows "
          f"({stats['skipped_price']} rows skipped for bad price, {stats['skipped_chain']} files for chains the app does not list)")


if __name__ == "__main__":
    main(sys.argv)
