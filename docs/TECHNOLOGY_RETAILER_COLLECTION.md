# Technology retailer price collection

Updated: 19 December 2026
Branch: `p3-a-remediation`
Implementation commit: `3911eea`

## Implemented

The technology price checker now includes an official Zora collector in
`scripts/collect_technology_retailer_offers.py`.

Official discovery pages:

- Zora national brochure: https://zora.bg/page/natsionalna-broshura
- Zora current offers: https://zora.bg/page/uredi-v-akciya

The collector discovers links to Zora product pages and reads their
JSON-LD Product data. An offer is accepted only when:

- The product has a valid GTIN/EAN with a valid check digit.
- The product page contains exactly one matching product record.
- The offer is an in-stock Schema.org Offer.
- The currency is EUR and the price is positive and has no more than
  two decimal places.
- The offer URL, when supplied, refers to the product page.

Duplicate GTINs within a collection run are ignored. The collector observes
the retailer's robots.txt rules and applies a minimum three-second delay
between Zora requests. The default product-page limit is 150; a smaller
`max_products` value can be supplied for focused tests.

## Product matching and publication path

Zora offers carry the GTIN in the `gtin` field. The price refresh SQL matches
that value against either:

- `products.barcode`, or
- `product_barcodes.barcode`.

A match is accepted only when it identifies exactly one active product
in the requested category. This avoids relying on product-name similarity.

Existing retailer identity matching remains in place for offers without a
GTIN, including the existing Techmart source-URL check. Retailer codes and
the existing catalogue schema are unchanged.

The collector is called by `scripts/check_daily_prices.py` for the
technology category. The checker reports collected offers; it does not
publish them to the database. Publication remains a separate operation
through the price refresh workflow.

## Retailer status

| Retailer | Status |
|---|---|
| Zora (`zora`) | Official brochure and current-offer discovery implemented; exact-GTIN offers collected. |
| Technomarket (`technomarket`) | Not active in automated collection. The brochure links inspected so far are campaign pages, not verified product pages. |
| Technopolis (`technopolis`) | Not included in automated collection. Its robots.txt disallows the collector's user agent. |

No intermediary brochure aggregators were added as retailers or primary
price sources.

## Verification recorded on 19 December 2026

- Python compilation succeeded for the collector, checker and refresh script.
- Backend tests: **187 passed, 11 skipped**.
- Focused Zora sample: **5 offers from 5 product pages**, zero failed GTINs.
- Full technology collection report: **53 offers**, from Ardes, Jar Computers,
  Techmart and Zora; 3 failed SKUs; 1 multi-retailer product; `ok: true`.

The full collection check took longer than expected because retailer requests
are sequential and rate-limited. This checker must not run as part of an
interactive app-opening request.

## Not yet implemented

- A scheduled/background worker for retailer collection and publication.
- A verified Technomarket product-page collector.
- Any interface changes or visual preview for this work.

The app should read the latest stored prices without waiting for retailer
web requests. Background collection and refresh scheduling are separate
follow-up work; the current checker is not evidence that this architecture
has already been deployed.
