#!/usr/bin/env python3
"""Check published prices and actual multi-retailer comparison from the public API."""

import argparse
from collections import defaultdict
from datetime import datetime, timezone
from decimal import Decimal
import json
from pathlib import Path
from time import sleep

import httpx

PRODUCT_CATEGORIES = ("groceries", "technology")
RETRYABLE_READ_STATUSES = {408, 500, 502, 503, 504}


def read(client, path, **params):
    for delay in (1, 2, None):
        try:
            response = client.get(path, params=params)
            response.raise_for_status()
            return response.json()
        except httpx.HTTPStatusError as exc:
            if delay is None or exc.response.status_code not in RETRYABLE_READ_STATUSES:
                raise
        except httpx.TransportError:
            if delay is None:
                raise
        sleep(delay)


def directory(client):
    offset = 0
    for _ in range(100):
        page = read(client, "/api/v1/merchant-directory", limit=200, offset=offset)
        yield from page["branches"]
        next_offset = page["next_offset"]
        if next_offset is None:
            return
        if next_offset <= offset:
            raise ValueError("Merchant directory pagination stalled")
        offset = next_offset
    raise ValueError("Merchant directory capacity exceeded")


def offers(client, category):
    for offset in range(0, 10000, 100):
        page = read(client, "/api/v1/national-offers", category_code=category, limit=100, offset=offset)
        yield from page
        if len(page) < 100:
            return
    raise ValueError("Online offer capacity exceeded")


def publication_key(row):
    return (
        row["product_id"], row["retailer_code"], row["source_reference"],
        Decimal(row["price_eur"]), datetime.fromisoformat(row["observed_at"]),
    )


def eligible_offer(row, now, published):
    if row["price_scope"] != "NATIONAL_ONLINE":
        return False
    amount = Decimal(row["price_eur"])
    return (
        amount.is_finite() and amount > 0
        and datetime.fromisoformat(row["valid_until"]) > now
        and (published is None or publication_key(row) in published)
    )


def verify_category(client, category, branches, now, published=None):
    towns_by_retailer = defaultdict(set)
    towns = {}
    for branch in branches:
        if branch["category_code"] != category:
            continue
        town_id = branch["locality_id"]
        towns[town_id] = branch["locality_name"]
        towns_by_retailer[branch["retailer_code"]].add(town_id)

    active_by_product = defaultdict(dict)
    for offer in offers(client, category):
        if eligible_offer(offer, now, published):
            active_by_product[offer["product_id"]][offer["retailer_code"]] = Decimal(offer["price_eur"])

    comparable_products = 0
    comparable_towns = set()
    sample = None
    for product, prices in sorted(active_by_product.items()):
        eligible = defaultdict(dict)
        for retailer, amount in prices.items():
            for town in towns_by_retailer[retailer]:
                eligible[town][retailer] = amount
        comparison_towns = {town for town, quotes in eligible.items() if len(quotes) >= 2}
        if not comparison_towns:
            continue
        for town in sorted(comparison_towns, key=lambda town: (towns[town], town)):
            actual = {
                row["retailer_code"]: Decimal(row["price_eur"])
                for row in read(client, "/api/v1/national-offers", category_code=category,
                                product_id=product, locality_id=town, limit=100)
                if eligible_offer(row, now, published)
            }
            if len(actual) < 2:
                continue
            comparable_products += 1
            comparable_towns.add(town)
            if sample is not None:
                continue
            sample = {
                "locality": towns[town], "product_id": product,
                "retailer_prices": {code: str(amount) for code, amount in sorted(actual.items())},
                "matches_national_amounts": actual == eligible[town],
            }

    # Comparison coverage is informational, not a publication acceptance gate.
    # Exact publication integrity (including observed_at and valid_until) is
    # checked separately by refresh_live_prices.check_published_feed.
    return {
        "ok": True,
        "comparison_available": sample is not None,
        "comparison_matches": None if sample is None else sample["matches_national_amounts"],
        "active_offers": sum(map(len, active_by_product.values())),
        "comparable_products": comparable_products,
        "comparable_localities": len(comparable_towns),
        "sample": sample,
        "scope": "current_publication" if published is not None else "all_valid_national_online",
        "note": "Live retailer comparison is diagnostic only; this report does not assess brochure or governmental-source retention.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("api_base")
    parser.add_argument("--publication-report", type=Path,
                        help="Limit comparisons to quotes verified by this publication run")
    args = parser.parse_args()
    publication = None
    if args.publication_report is not None:
        try:
            publication = json.loads(args.publication_report.read_text())
            if not isinstance(publication, dict):
                raise ValueError("Expected a publication report object")
        except (OSError, ValueError) as exc:
            print(json.dumps({"publication": {"ok": False, "error": type(exc).__name__}}))
            return 1
    with httpx.Client(base_url=args.api_base, timeout=30, follow_redirects=False) as client:
        errors = (httpx.HTTPError, KeyError, TypeError, ValueError, ArithmeticError, AttributeError)
        try:
            branches = list(directory(client))
        except errors as exc:
            result = {"directory": {"ok": False, "error": type(exc).__name__}}
        else:
            now = datetime.now(timezone.utc)
            result = {}
            for category in PRODUCT_CATEGORIES:
                try:
                    published = None
                    if publication is not None:
                        verification = publication.get(category, {}).get("api_verification", {})
                        if verification.get("ok") is not True or not verification.get("offers"):
                            result[category] = {"ok": False, "error": "NoVerifiedPublication"}
                            continue
                        published = {publication_key(row) for row in verification["offers"]}
                    result[category] = verify_category(client, category, branches, now, published)
                except errors as exc:
                    result[category] = {"ok": False, "error": type(exc).__name__}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if all(item["ok"] for item in result.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
