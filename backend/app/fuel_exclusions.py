"""Fuel brands explicitly excluded from the app's station listings."""

import re

EXCLUDED_FUEL_RETAILER_CODES = frozenset({"benita", "sng"})
_EXCLUDED_BRAND_TOKEN = re.compile(r"[a-z0-9]+")


def is_excluded_fuel_brand(*values: str | None) -> bool:
    """Match only standalone BENITA/SNG brand tokens in names and source IDs."""
    for value in values:
        if not isinstance(value, str) or not value:
            continue
        tokens = set(_EXCLUDED_BRAND_TOKEN.findall(value.casefold()))
        if tokens.intersection(EXCLUDED_FUEL_RETAILER_CODES):
            return True
    return False
