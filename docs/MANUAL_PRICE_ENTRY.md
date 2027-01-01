# Legacy manual batch-import utility

**This document describes a legacy/manual batch-import utility only. It is not the approved recurring price-check workflow.** The owner-requested product behavior is a weekly in-app reminder for the automatic price-check routine; do not describe that requirement as manual field work. Fuelo is the fuel-price source.

The utility below validates pre-prepared observations and supports a separately approved import. It does not implement the in-app reminder or automatic price-check routine. Do not scrape, crawl, parse HTML/JSON-LD, call undocumented endpoints, or automatically copy provider content unless a source-specific method is separately documented and approved.

Record the generally available price. The current batch schema does not encode
loyalty-card eligibility, so do not publish a card-only price as if it were
available to everyone. The first grocery example records T MARKET's no-card
price and deliberately excludes its lower loyalty-card price.

## Batch format

Use `data/manual-price-batch.example.json` as the schema. Each row identifies
an existing catalogue product and retailer, the displayed EUR price, the source
page URL, an optional timezone-aware source observation timestamp, and a
timezone-aware validity end. Set `observed_at` to JSON `null` when the source
does not state when the price was observed; do not guess.

- Fuel observations expire within 24 hours.
- Grocery and technology observations expire within 31 days.
- Use the exact source URL. Record the source observation time only when it is known.
- The importer records `collected_at` when the batch is published and the verifier time separately.
- The app's **Обновено на** date uses `collected_at`, not the source observation or approval time.
- If `observed_at` is null, the fuel validity limit is measured from collection/publication time.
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

## First grocery batch

`data/manual-price-batch-2026-12-20.json` contains two manually transcribed
T MARKET brochure observations: сирене „Дунавия“ 400 g (€4.60) and кисело
мляко OLYMPUS 3.6% 400 g (€0.87). Both are the generally available, no-card
prices; card-only prices are excluded. The batch is a draft and has not been
published. The importer checks that each product and retailer are active and
in the same category when an approved `--apply` is run.
