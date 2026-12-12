from datetime import datetime, timezone
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))


def test_rotation(monkeypatch):
    import check_daily_prices as checks

    monkeypatch.setenv("TECHNOLOGY_ROTATION", "daily")
    slots = [checks.technology_codes(datetime(2026, 12, 12, hour, tzinfo=timezone.utc))
             for hour in range(0, 24, 4)]
    assert len(set().union(*slots)) == 1000
    assert all(set(checks.TECHMART_SKUS).issubset(slot) for slot in slots)


def test_dated_fuel():
    import fuelo_daily as fuel

    def row(text):
        return "<tr><td>" + text.replace("|", "</td><td>") + "</td></tr>"

    now = datetime(2026, 12, 12, tzinfo=timezone.utc)
    html = ("за 12 декември 2026 €/л" + row("|А95|Дизел|Автогаз|Метан|Дизел+|A98+")
            + row("OMV|1,11|1.22|||1.33|1.44") + row("Средна цена|1.11|1.22|0.55||1.33|1.44"))
    assert len(fuel.feed(fuel.parse_daily(html, now))["prices"]) == 4
    for bad in ("12 декември", "€/л", "А95", "1,11"):
        with pytest.raises(ValueError):
            fuel.parse_daily(html.replace(bad, "invalid"), now)
