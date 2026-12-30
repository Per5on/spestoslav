# Store branch seed data

- `store_branches_seed.csv`: branch records, address, locality, optional coordinates and source.
- `retailer_source_registry.csv`: retailer coverage across all four app categories and store-locator research status.

Include branches from official retailer sources, plus explicitly owner-approved third-party directory listings marked with their provenance. Blank coordinates/postal codes mean they were not provided by the source; never invent them. Locality matching uses the existing `inhabited_localities` catalogue. Keep source URL and checked date for each branch. Deactivate closed branches rather than silently deleting them.

The current branch seed contains 1597 source-backed records across 26 represented retailers; it is not a complete national inventory. The retailer registry covers the current catalogue; empty locator URLs are research tasks.

BENITA contributes 30 official-directory entries checked 2026-12-30. BENITA 17 is excluded because the official directory marks it under repair; BENITA 22, 25 and 37 are included using the published location text even where no canonical locality link is available. Nine BENITA branches currently have no `locality_id`; their settlement, municipality and region text is retained for Level A fallback matching. No coordinates are inferred.

SNG contributes three third-party-directory listings (Варна, Добрич and Шумен), clearly marked `THIRD_PARTY_DIRECTORY`. The chain-level source link is the IQ Card station directory, page 11: https://stations.iqcard.at/de/tankstellen-getlistpdf/BG/#page=11. These are not represented as official SNG-confirmed records.

Sources checked 2026-11-14:
- Kaufland: https://www.kaufland.bg/moyat-kaufland/uslugi/filiali/veliko-trnovo-8600.html
- Lidl: https://www.lidl.bg/s/bg-BG/magazini/veliko-tarnovo/ul-narodni-buditeli-25/ and https://www.lidl.bg/s/bg-BG/magazini/veliko-tarnovo/ul-seres-3/
- Technopolis: https://www.technopolis.bg/stores
- Technomarket: https://www.technomarket.bg/magazini/veliko-tyrnovo/tehnomarket-veliko-tyrnovo
- Zora directory: https://zora.bg/stores

Structural validation: `python scripts/validate_inventory.py` checks provenance fields, duplicate branch keys and exact canonical name/municipality/region matches. The 15 November cleanup normalized two Fantastico region aliases to София; it did not change source addresses or advance source verification dates.
