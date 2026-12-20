"""Report whether the manually transcribed official-hours batch needs review.

This is deliberately offline: it never visits retailer websites or writes to a database.
"""

import json
import os
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
BATCH = ROOT / "data/working-hours/manual-verified-2026-12-20.json"


def main() -> int:
    payload = json.loads(BATCH.read_text(encoding="utf-8"))
    checked_at = datetime.fromisoformat(payload["checked_at"].replace("Z", "+00:00"))
    if checked_at.tzinfo is None:
        raise ValueError("Hours source batch must have a timezone-aware checked_at")
    now = datetime.now(timezone.utc)
    age_days = (now - checked_at.astimezone(timezone.utc)).total_seconds() / 86400
    records = payload["records"]
    weekly = sum(bool(record.get("weekly")) for record in records)
    exceptions = sum(len(record.get("exceptions", [])) for record in records)
    stale = age_days > 45
    status = "REVIEW REQUIRED" if stale else "WITHIN REVIEW WINDOW"
    lines = [
        "## Retailer working-hours source review",
        f"- Status: **{status}**",
        f"- Last manual source check: {checked_at.isoformat()}",
        f"- Age: {age_days:.1f} days",
        f"- Branch records: {len(records)}",
        f"- Weekly schedules: {weekly}",
        f"- Date exceptions: {exceptions}",
        "- Collection mode: manual source review only; no scraping and no database writes.",
    ]
    report = "\n".join(lines) + "\n"
    print(report)
    summary = os.getenv("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as output:
            output.write(report)
    return 1 if stale else 0


if __name__ == "__main__":
    raise SystemExit(main())
