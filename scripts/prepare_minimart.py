"""Generate an offline store supplement from the daily KZP ZIP and known locality links."""
import argparse
import json
import re
import zipfile
from pathlib import Path

from load_kolkostruva_prices import csv_members, csv_rows, retailer_code

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "mobile/assets/catalogue/minimart.json"


def prepare(archive, links):
    stores = {}
    pending = []
    for member in csv_members(archive):
        if retailer_code(member) != "mini_mart":
            continue
        for code, label in {(r[0].strip(), r[1].strip()) for r in csv_rows(archive, member)}:
            match = re.fullmatch(r"Минимарт, (\d{4}) (.+)", label)
            if not match or code not in links:
                pending.append([code, label])
                continue
            number, address = match.groups()
            branch = dict(links[code], id=f"mini_mart:{number}", category_code="groceries",
                          branch_name=f"№ {number}", address=address, retailer_code="mini_mart",
                          retailer_name="Mini Mart")
            if stores.setdefault(number, branch) != branch:
                raise ValueError(f"Conflicting Mini Mart number {number}")
    if not stores:
        raise ValueError("No mapped Mini Mart stores")
    return [stores[n] for n in sorted(stores)], sorted(pending)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args()
    links = json.loads((ROOT / "data/minimart-localities.json").read_text())
    with zipfile.ZipFile(args.archive) as source:
        branches, review = prepare(source, links)
    args.out.write_text(json.dumps({"archive": args.archive.name, "branches": branches, "review": review},
                                   ensure_ascii=False, separators=(",", ":")) + "\n")
    print(len(branches), "mapped,", len(review), "unresolved", review[:3])
