#!/usr/bin/env python3
"""Link the app's localities to official NSI EKATTE settlement codes (table locality_ekatte).

Usage:  python scripts/load_locality_ekatte.py [--archive Ekatte-2025-json.zip] [--database-url URL]
                                               [--apply] [--include-review] [--report report.csv]

Without --archive the 2025 JSON archive is downloaded from nsi.bg. Without --apply nothing is written.
Matching uses the municipality code and the settlement name; the administrative (kmetstvo) code breaks ties.
  exact   one official settlement with the same name in the same municipality (written)
  review  same name and region but a different municipality, e.g. a municipality created later (written only
          with --include-review, after a person has looked at the report)
Places with no official settlement (hamlets, quarters) and ambiguous names are reported and never guessed.
An existing row is never changed: a different code for the same place, or a code already used by another place,
is reported as a conflict.
"""

import argparse
import csv
import hashlib
import json
import os
import re
import sys
import tempfile
import urllib.request
import zipfile
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

import psycopg

ROOT = Path(__file__).resolve().parents[1]
LOCALITIES = ROOT / "data" / "bulgaria_localities.csv"
SOURCE_URL = "https://www.nsi.bg/nrnm/ekatte/archive/json/Ekatte-2025-json.zip/download"
INSERT = """INSERT INTO locality_ekatte (locality_id, ekatte_code, source_reference, source_as_of)
    VALUES (%s, %s, %s, %s) ON CONFLICT DO NOTHING"""


def normalize(text):
    return re.sub(r"[\s\"'„“”.-]+", " ", text.casefold()).strip()


def source_id(row):
    """The stable identity scripts/import_localities_to_db.py gives every locality."""
    identity = "|".join((
        row["settlement_name_bg"].strip().casefold(), row["settlement_name_latin"].strip().casefold(),
        row["municipality_code"].strip(), row["oblast_code"].strip(),
    ))
    return hashlib.md5(identity.encode("utf-8")).hexdigest()


def read_archive(path):
    """Return (settlements, data_as_of) from the NSI JSON archive."""
    with zipfile.ZipFile(path) as archive:
        records = json.loads(archive.read("ek_atte.json").decode("utf-8"))
    settlements = [r for r in records if "ekatte" in r]
    as_of = next((r["Данните са актуални към"] for r in records if "Данните са актуални към" in r), None)
    return settlements, datetime.strptime(as_of, "%d/%m/%Y").date() if as_of else None


def match_localities(rows, settlements):
    """Return {'exact': [...], 'review': [...], 'ambiguous': [...], 'unresolved': [...], 'unused': [...]}."""
    by_municipality = defaultdict(list)
    for item in settlements:
        by_municipality[(item.get("obshtina"), normalize(item["name"]))].append(item)
    exact, ambiguous, pending = [], [], []
    for row in rows:
        found = by_municipality.get((row["municipality_code"].strip(), normalize(row["settlement_name_bg"])), [])
        if len(found) > 1:
            tied = [item for item in found if item.get("kmetstvo") == row["settlement_admin_code"].strip()]
            found = tied if len(tied) == 1 else found
        if len(found) == 1:
            exact.append((row, found[0]))
        elif found:
            ambiguous.append((row, [item["ekatte"] for item in found]))
        else:
            pending.append(row)
    taken = Counter(item["ekatte"] for _, item in exact)
    duplicated = {code for code, count in taken.items() if count > 1}
    ambiguous += [(row, [item["ekatte"]]) for row, item in exact if item["ekatte"] in duplicated]
    exact = [(row, item) for row, item in exact if item["ekatte"] not in duplicated]
    free = defaultdict(list)
    for item in settlements:
        if item["ekatte"] not in {i["ekatte"] for _, i in exact}:
            free[(item["oblast"], normalize(item["name"]))].append(item)
    candidates = [(row, free.get((row["oblast_code"].strip(), normalize(row["settlement_name_bg"])), []))
                  for row in pending]
    claims = Counter(found[0]["ekatte"] for _, found in candidates if len(found) == 1)
    review = [(row, found[0]) for row, found in candidates if len(found) == 1 and claims[found[0]["ekatte"]] == 1]
    reviewed = {row["settlement_name_bg"] + row["municipality_code"] for row, _ in review}
    unresolved = [row for row in pending if row["settlement_name_bg"] + row["municipality_code"] not in reviewed]
    used = {item["ekatte"] for _, item in exact + review}
    return {"exact": exact, "review": review, "ambiguous": ambiguous, "unresolved": unresolved,
            "unused": [item for item in settlements if item["ekatte"] not in used]}


def store(conn, links, as_of):
    """Insert links [(source_id, code)]; never change an existing row. Returns counts and conflicts."""
    with conn.cursor() as cur:
        cur.execute("SELECT source_id, id FROM inhabited_localities WHERE source = 'GEONAMES'")
        ids = dict(cur.fetchall())
        cur.execute("SELECT locality_id, ekatte_code FROM locality_ekatte")
        by_locality = dict(cur.fetchall())
        by_code = {code: locality for locality, code in by_locality.items()}
        added, same, conflicts, missing = [], 0, [], 0
        for sid, code in links:
            locality = ids.get(sid)
            if locality is None:
                missing += 1
            elif by_locality.get(locality) == code:
                same += 1
            elif locality in by_locality or code in by_code:
                conflicts.append((sid, code))
            else:
                added.append((locality, code, SOURCE_URL, as_of))
                by_locality[locality], by_code[code] = code, locality
        cur.executemany(INSERT, added)
    return {"inserted": len(added), "already_present": same, "conflicts": conflicts, "not_in_database": missing}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--archive")
    parser.add_argument("--database-url", default=os.getenv("DATABASE_URL"))
    parser.add_argument("--apply", action="store_true", help="write to the database (default: report only)")
    parser.add_argument("--include-review", action="store_true", help="also write the 'review' matches")
    parser.add_argument("--report", help="write every match and every unmatched place to this CSV file")
    args = parser.parse_args(argv)
    path = args.archive
    if not path:
        path = Path(tempfile.gettempdir()) / "Ekatte-2025-json.zip"
        request = urllib.request.Request(SOURCE_URL, headers={"User-Agent": "spestoslav-ekatte-loader"})
        with urllib.request.urlopen(request, timeout=120) as response:
            Path(path).write_bytes(response.read())
    settlements, as_of = read_archive(path)
    if len(settlements) < 5000 or as_of is None:
        sys.exit("The archive does not look like the NSI EKATTE settlement list; nothing was done.")
    with LOCALITIES.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    result = match_localities(rows, settlements)
    print(f"EKATTE data as of {as_of}: {len(settlements)} settlements; {len(rows)} app localities")
    print(f"exact {len(result['exact'])} | review {len(result['review'])} | ambiguous {len(result['ambiguous'])} | "
          f"no official settlement {len(result['unresolved'])} | official settlements without a place {len(result['unused'])}")
    if args.report:
        with open(args.report, "w", encoding="utf-8", newline="") as out:
            writer = csv.writer(out)
            writer.writerow(["status", "name_bg", "municipality", "region", "ekatte_code", "official_municipality"])
            for status in ("exact", "review"):
                for row, item in result[status]:
                    writer.writerow([status, row["settlement_name_bg"], row["municipality_name_source"].split(" / ")[0],
                                     row["oblast_name_source"].split(" / ")[0], item["ekatte"], item["obshtina_name"]])
            for row, codes in result["ambiguous"]:
                writer.writerow(["ambiguous", row["settlement_name_bg"], row["municipality_name_source"].split(" / ")[0],
                                 row["oblast_name_source"].split(" / ")[0], "|".join(codes), ""])
            for row in result["unresolved"]:
                writer.writerow(["no_official_settlement", row["settlement_name_bg"],
                                 row["municipality_name_source"].split(" / ")[0], row["oblast_name_source"].split(" / ")[0], "", ""])
    if not args.apply:
        print("Report only: nothing was written. Add --apply to write the matches.")
        return
    if not args.database_url:
        sys.exit("Set DATABASE_URL or pass --database-url.")
    chosen = result["exact"] + (result["review"] if args.include_review else [])
    links = [(source_id(row), item["ekatte"]) for row, item in chosen]
    with psycopg.connect(args.database_url.replace("postgresql+psycopg://", "postgresql://")) as conn:
        outcome = store(conn, links, as_of)
    print(f"Inserted {outcome['inserted']}; already present {outcome['already_present']}; "
          f"not in this database {outcome['not_in_database']}; conflicts {len(outcome['conflicts'])}")
    for sid, code in outcome["conflicts"][:10]:
        print("CONFLICT:", sid, code)


if __name__ == "__main__":
    main()