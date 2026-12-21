from datetime import datetime, timezone
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))


def test_rotation(monkeypatch):
    import check_daily_prices as checks

    monkeypatch.setenv("TECHNOLOGY_ROTATION", "daily")
    slots = [checks.technology_codes(datetime(2026, 12, 12, hour, tzinfo=timezone.utc))
             for hour in range(0, 24, 4)]
    assert len(set().union(*slots)) == 1000
    assert all(set(checks.TECHMART_SKUS).issubset(slot) for slot in slots)


