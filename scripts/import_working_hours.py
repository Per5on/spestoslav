"""Import manually verified official chain-wide retailer hours. Dry-run is the default."""

import argparse
import json
import os
import re
import sys
import unicodedata
from datetime import date, datetime, time
from pathlib import Path
from sqlalchemy import func, select
from sqlalchemy.orm import Session

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "backend"))

from app.db import normalize_database_url  # noqa: E402
from app.models import (  # noqa: E402
    RetailerHoursSchedule, RetailerWeeklyHours, RetailerHoursException,
    Retailer, StoreBranch,
)


def normalize(value: str) -> str:
    value = unicodedata.normalize("NFKC", value).casefold()
    return re.sub(r"[^\w]", "", value)


def load_batch(path: Path):
    payload = json.loads(path.read_text(encoding="utf-8"))
    if payload.get("schema_version") != 1:
        raise ValueError("Unsupported working-hours batch schema")
    checked_at = datetime.fromisoformat(payload["checked_at"].replace("Z", "+00:00"))
    if checked_at.tzinfo is None:
        raise ValueError("checked_at must include a timezone")
    effective_from = date.fromisoformat(payload["effective_from"])
    for record in payload["records"]:
        if record.get("scope") != "CHAIN_WIDE":
            raise ValueError("Working-hours records must be explicitly marked CHAIN_WIDE")
        if not record.get("retailer_code"):
            raise ValueError("Every chain-wide schedule requires retailer_code")
        if not record["source_url"].startswith("https://"):
            raise ValueError("Official source URLs must use HTTPS")
        weekly = record.get("weekly", [])
        if weekly and (len(weekly) != 7 or {row["weekday"] for row in weekly} != set(range(7))):
            raise ValueError("A weekly schedule must contain exactly one row for every weekday")
        if not weekly and record.get("status", "VERIFIED") == "VERIFIED":
            raise ValueError("Verified schedules require a complete weekly schedule")
        if record.get("status", "VERIFIED") not in {"VERIFIED", "NOT_PUBLISHED", "UNAVAILABLE"}:
            raise ValueError("Unsupported schedule status")
        for row in weekly:
            if row.get("is_closed"):
                if row.get("opens_at") or row.get("closes_at"):
                    raise ValueError("Closed days cannot have opening/closing times")
            elif not row.get("opens_at") or not row.get("closes_at"):
                raise ValueError("Open days require both opening and closing times")
        for exception in record.get("exceptions", []):
            date.fromisoformat(exception["date"])
            if not exception.get("source_url", record["source_url"]).startswith("https://"):
                raise ValueError("Exception source URLs must use HTTPS")
            if exception.get("is_closed"):
                if exception.get("opens_at") or exception.get("closes_at"):
                    raise ValueError("Closed exceptions cannot have opening/closing times")
            elif not exception.get("opens_at") or not exception.get("closes_at"):
                raise ValueError("Open exceptions require both opening and closing times")
    return payload, checked_at, effective_from


def match_retailer(db: Session, record: dict):
    return db.scalars(
        select(Retailer).where(
            Retailer.active.is_(True),
            Retailer.code == record["retailer_code"],
            Retailer.name == record["retailer_name"],
        )
    ).all()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch", type=Path, default=ROOT / "data/working-hours/manual-verified-2026-12-20.json")
    parser.add_argument("--apply", action="store_true", help="Write verified schedules; requires explicit environment approval")
    args = parser.parse_args()
    payload, checked_at, effective_from = load_batch(args.batch)
    database_url = os.getenv("DATABASE_URL", "")
    if not database_url:
        raise SystemExit("DATABASE_URL is required for read-only retailer matching")
    if args.apply and os.getenv("WORKING_HOURS_IMPORT_APPROVED") != "YES":
        raise SystemExit("Set WORKING_HOURS_IMPORT_APPROVED=YES to authorize writes")
    from sqlalchemy import create_engine
    engine = create_engine(normalize_database_url(database_url), pool_pre_ping=True)
    matched = []
    try:
        with Session(engine) as db:
            for record in payload["records"]:
                candidates = match_retailer(db, record)
                if len(candidates) != 1:
                    raise SystemExit(f"{record['retailer_name']}: expected one active retailer match, found {len(candidates)}")
                retailer = candidates[0]
                branch_count = db.scalar(select(func.count()).select_from(StoreBranch).where(StoreBranch.retailer_code == retailer.code, StoreBranch.active.is_(True)))
                matched.append((record, retailer))
                print(f"MATCH {retailer.name} | chain-wide | {branch_count} active branches")
            print(f"Matched {len(matched)} of {len(payload['records'])} retailer schedules.")
            if not args.apply:
                print("DRY RUN — no database rows changed.")
                return
            for record, retailer in matched:
                schedule = db.get(RetailerHoursSchedule, retailer.code)
                if schedule is None:
                    schedule = RetailerHoursSchedule(retailer_code=retailer.code)
                    db.add(schedule)
                schedule.status = record.get("status", "VERIFIED")
                schedule.source_url = record["source_url"]
                schedule.checked_at = checked_at
                schedule.effective_from = effective_from
                schedule.parser_id = record["parser_id"]
                db.flush()
                db.query(RetailerWeeklyHours).filter_by(retailer_code=retailer.code).delete()
                db.query(RetailerHoursException).filter_by(retailer_code=retailer.code).delete()
                for row in record.get("weekly", []):
                    db.add(RetailerWeeklyHours(retailer_code=retailer.code, weekday=row["weekday"], is_closed=bool(row.get("is_closed", False)), opens_at=time.fromisoformat(row["opens_at"]) if row.get("opens_at") else None, closes_at=time.fromisoformat(row["closes_at"]) if row.get("closes_at") else None))
                for exception in record.get("exceptions", []):
                    db.add(RetailerHoursException(retailer_code=retailer.code, exception_date=date.fromisoformat(exception["date"]), label=exception["label"], is_closed=bool(exception.get("is_closed", False)), opens_at=time.fromisoformat(exception["opens_at"]) if exception.get("opens_at") else None, closes_at=time.fromisoformat(exception["closes_at"]) if exception.get("closes_at") else None, source_url=exception.get("source_url", record["source_url"])))
            db.commit()
            print("APPLIED — chain-wide retailer schedules saved.")
    finally:
        engine.dispose()


if __name__ == "__main__":
    main()
