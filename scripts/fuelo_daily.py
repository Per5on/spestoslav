"""Read a dated Bulgarian Fuelo table as indicative chain averages, never station quotes."""
from datetime import datetime
from decimal import Decimal
from html.parser import HTMLParser
import json
import re
from zoneinfo import ZoneInfo

SOFIA = ZoneInfo("Europe/Sofia")
MONTHS = "януари февруари март април май юни юли август септември октомври ноември декември".split()
GRADES = ("petrol", "diesel", "lpg", None, "dieselPlus", "petrol98")
CHAINS = {"eko", "lukoil", "omv", "petrol", "rompetrol", "shell"}


class Table(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = []
        self.row = []
        self.cell = None

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.row = []
        if tag in ("td", "th"):
            self.cell = []

    def handle_data(self, data):
        if self.cell is not None:
            self.cell.append(data)

    def handle_endtag(self, tag):
        if tag in ("td", "th") and self.cell is not None:
            self.row.append(" ".join(" ".join(self.cell).split()))
            self.cell = None
        if tag == "tr":
            self.rows.append(self.row)


def parse_daily(html, now):
    local = now.astimezone(SOFIA)
    date = f"{local.day} {MONTHS[local.month-1]} {local.year}"
    if not re.search(rf"за 0?{date}\b", html) or "€/л" not in html:
        raise ValueError("Unexpected Fuelo date or unit")
    parser = Table()
    parser.feed(html)
    header = ["", "А95", "Дизел", "Автогаз", "Метан", "Дизел+", "A98+"]
    if parser.rows.count(header) != 1:
        raise ValueError("Unexpected Fuelo grade columns")
    chains = {}
    country = {}
    for row in parser.rows[parser.rows.index(header)+1:]:
        if not row or row[0] == "Детайли":
            break
        name = row[0].lower()
        average = name == "средна цена"
        if not average and name not in CHAINS:
            continue
        if len(row) != len(header) or name in chains:
            raise ValueError("Unexpected Fuelo row")
        prices = {}
        for grade, cell in zip(GRADES, row[1:]):
            if not grade or not cell:
                continue
            value = (cell.split()[0] if average else cell).replace(",", ".")
            if not re.fullmatch(r"[0-9]+[.][0-9]{1,2}", value) or not 0 < Decimal(value) <= 10:
                raise ValueError("Invalid Fuelo price")
            prices[grade] = float(value)
        if average:
            country = prices
        else:
            chains[name] = prices
    if len(country) != 5 or not chains:
        raise ValueError("Incomplete Fuelo table")
    return {"observed_at": local.replace(hour=0, minute=0, second=0, microsecond=0).isoformat(),
            "source": f"https://bg.fuelo.net/prices/date/{local.date()}", "country": country, "chains": chains}


def fetch(client, now):
    response = client.get(f"https://bg.fuelo.net/prices/date/{now.astimezone(SOFIA).date()}")
    response.raise_for_status()
    return parse_daily(response.text, now)


def feed(snapshot):
    return {"currency": "EUR", "unit": "L", "observed_at": snapshot["observed_at"],
            "prices": [{"retailer": chain, "fuel": grade, "price": str(amount)}
                       for chain, prices in snapshot["chains"].items() for grade, amount in prices.items()]}


if __name__ == "__main__":
    import httpx

    with httpx.Client(timeout=20, follow_redirects=False) as client:
        print(json.dumps(fetch(client, datetime.now(SOFIA)), indent=2))
