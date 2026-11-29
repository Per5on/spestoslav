#!/usr/bin/env python3
"""Bundle reviewed public online offers and the matching catalogue records."""

from datetime import datetime, timezone
from decimal import Decimal
import json
from pathlib import Path
from urllib.parse import urlencode, urlsplit
from urllib.request import urlopen

API = 'https://spestoslav-api.onrender.com/api/v1'
DESTINATION = Path(__file__).resolve().parents[1] / 'mobile/src/catalog/startupPrices.json'
OFFER_FIELDS = ('product_id', 'retailer_code', 'price_eur', 'price_scope', 'observed_at', 'valid_until', 'source_reference')
PRODUCT_FIELDS = ('id', 'name', 'category_code', 'brand', 'package_quantity', 'package_unit',
                  'group_code', 'source_product_code', 'source_category')


def pages(path, category):
    for offset in range(0, 10000, 100):
        query = urlencode({'category_code': category, 'limit': 100, 'offset': offset})
        with urlopen(f'{API}/{path}?{query}', timeout=20) as response:
            rows = json.load(response)
        yield from rows
        if len(rows) < 100:
            return
    raise ValueError(f'{category} exceeded the pagination limit')


def snapshot(category, now):
    offers = []
    for row in pages('national-offers', category):
        if row['price_scope'] != 'NATIONAL_ONLINE':
            continue
        observed = datetime.fromisoformat(row['observed_at'])
        expires = datetime.fromisoformat(row['valid_until'])
        price = Decimal(row['price_eur'])
        source = urlsplit(row['source_reference'])
        if observed <= now < expires and price.is_finite() and price > 0 and source.scheme == 'https' and source.hostname:
            offers.append({field: row[field] for field in OFFER_FIELDS})
    ids = {row['product_id'] for row in offers}
    products = [{field: row[field] for field in PRODUCT_FIELDS if row.get(field) is not None}
                for row in pages('products', category) if row['id'] in ids and row['category_code'] == category]
    if not ids or ids != {row['id'] for row in products}:
        raise ValueError(f'{category} is missing reviewed offers or product identities')
    return {'products': sorted(products, key=lambda row: row['id']),
            'offers': sorted(offers, key=lambda row: (row['product_id'], row['retailer_code']))}


if __name__ == '__main__':
    now = datetime.now(timezone.utc)
    data = {category: snapshot(category, now) for category in ('groceries', 'technology')}
    DESTINATION.write_text(json.dumps(data, ensure_ascii=False, separators=(',', ':')) + '\n')
    for category, rows in data.items():
        print(category, len(rows['products']), 'products,', len(rows['offers']), 'offers')
