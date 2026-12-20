# Manual price entry

External source acquisition for Fuelo, Broshura and other providers is manual:
open the source page, read the displayed offer, and transcribe the observation.
Do not scrape, crawl, parse HTML/JSON-LD, call undocumented endpoints, or
automatically copy source content.

## Batch format

Use `data/manual-price-batch.example.json` as the schema. Each row identifies
an existing catalogue product and retailer, the displayed EUR price, the source
page URL, and timezone-aware observation/expiry timestamps.

- Fuel observations expire within 24 hours.
- Grocery and technology observations expire within 31 days.
- Use the exact source URL and the date/time actually observed.
- Do not infer missing prices, product matches, or validity dates.
- A product and retailer must both be active and belong to the same category.
- Ambiguous product matches must be resolved against the catalogue before entry.

## Validate without writing

```bash
python3 scripts/import_manual_prices.py data/manual-price-batch.json
```

This validates the pasted batch and prints a summary. It does not connect to a
database or write anything.

## Explicit publication

Only after a separate approval to publish a specific batch:

```bash
PRICE_PUBLISH_DATABASE_URL='…' \
PRICE_REUSE_APPROVED_CATEGORIES='fuel groceries technology' \
python3 scripts/import_manual_prices.py data/manual-price-batch.json --apply
```

The importer rejects the whole batch if any row fails to match an active product
and retailer in the same category. It publishes only national offers and records
the source URL, observation time, validity and `manual-entry` verifier.

The example file is documentation only; never publish it as-is.
