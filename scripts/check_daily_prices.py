#!/usr/bin/env python3
"""Check approved public price sources and emit a count and freshness report."""

import argparse
from collections import defaultdict
from datetime import datetime, timezone
import json
import os

import httpx
import fuelo_daily

import collect_karai_fuel_offers as karai
import collect_techmart_offers as techmart
import collect_storefront_offers as storefront

TECHMART_SKUS = ("46637", "43832", "43957", "46638", "45769", "18860", "2678", "333", "15720")
SOURCE_ERRORS = (httpx.HTTPError, ValueError, TypeError, KeyError, AttributeError)


def technology_codes(now):
    """Match the four-hour publication schedule, keeping popular items in every run."""
    if os.getenv("TECHNOLOGY_ROTATION") != "daily":
        return TECHMART_SKUS
    catalogue = json.loads(techmart.CATALOGUE.read_text())["products"]
    codes = sorted({item["source_product_code"] for item in catalogue} - set(TECHMART_SKUS))
    slot = now.astimezone(timezone.utc).hour // 4
    return (*TECHMART_SKUS, *codes[slot::6])


def product_offers(category, client, failed_sku):
    if category == "groceries":
        yield from storefront.collect("t_market", client, failed_sku)
        yield from storefront.collect("bulmag", client, failed_sku)
    else:
        try:
            codes = technology_codes(datetime.now(timezone.utc))
            for row in techmart.collect(codes, client, on_failed_sku=failed_sku):
                yield {**row, "retailer": "techmart"}
        except httpx.HTTPError:
            for sku in codes:
                failed_sku(sku)
        yield from storefront.collect("ardes", client, failed_sku)
        yield from storefront.collect("jar_computers", client, failed_sku)
        import collect_technology_retailer_offers as retailer_gtin
        yield from retailer_gtin.collect("technomarket", client, failed_sku)
        yield from retailer_gtin.collect("zora", client, failed_sku)


def check(category, client):
    if category in ("groceries", "technology"):
        failed = []
        rows = list(product_offers(category, client, failed.append))
        if not rows:
            raise ValueError("No usable online offers")
        retailers_by_product = defaultdict(set)
        for row in rows:
            retailers_by_product[row["code"]].add(row["retailer"])
        return {
            "retailers": sorted({row["retailer"] for row in rows}),
            "count": len(rows), "failed_skus": failed,
            "multi_retailer_products": {
                code: sorted(retailers) for code, retailers in sorted(retailers_by_product.items())
                if len(retailers) >= 2
            },
        }
    if os.getenv("PRICE_REUSE_FUELO_APPROVED") == "1":
        daily = attempt(lambda: {"snapshot": fuelo_daily.fetch(client, datetime.now(timezone.utc))})
        if daily["ok"]:
            snapshot = daily["snapshot"]
            rows = fuelo_daily.feed(snapshot)["prices"]
            return {"source": snapshot["source"], "count": len(rows),
                    "observed_at": snapshot["observed_at"], "chains": len(snapshot["chains"]),
                    "fuel_types": sorted({row["fuel"] for row in rows})}
    response = client.get(karai.API)
    response.raise_for_status()
    rows, observed = karai.offers(response.json(), datetime.now(timezone.utc))
    return {
        "source": karai.ATTRIBUTION, "count": len(rows), "observed_at": observed.isoformat(),
        "chains": len({row["retailer"] for row in rows}),
        "fuel_types": sorted({row["fuel"] for row in rows}),
    }


def attempt(operation):
    try:
        return {"ok": True, **operation()}
    except SOURCE_ERRORS as exc:
        # HTTP errors contain request URLs that may include a public frontend nonce.
        return {"ok": False, "error": type(exc).__name__}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("category", choices=("groceries", "technology", "fuel"))
    args = parser.parse_args()
    with httpx.Client(timeout=25, follow_redirects=False, headers={"User-Agent": techmart.AGENT}) as client:
        result = attempt(lambda: check(args.category, client))
    print(json.dumps({
        "category": args.category, "checked_at": datetime.now(timezone.utc).isoformat(), **result,
    }, ensure_ascii=False, indent=2))
    if not result["ok"]:
        raise SystemExit(1)
