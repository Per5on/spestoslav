# Alpha.6 Preview 025 — remediation status and handoff

**Last reconciled:** 22 December 2026  
**Repository:** `Per5on/spestoslav`  
**Active branch:** `p3-a-remediation`  
**Latest mobile brand-mark revision:** `5556653111ee36f75438ee1b906d50a3a239546b` (immediate local monogram fallback; the current implementation still downloads remote station logos at runtime).  
**App metadata:** `0.6.0-alpha.6`, preview sequence `025`, Android package `bg.spestoslav.alpha`  
**Project state:** ACTIVE — physical-device acceptance is verified; automated receipt regression and preview/data acceptance remain open.

This is the consolidated current task list. It supersedes older "current" checkpoints in
`PROJECT_STATUS.md`, `CODEX_HANDOFF.md`, `ACTIVITY_LOG.md` and
`PROJECT_COMMUNICATION.md`. Those files remain historical evidence; do not treat their
November/12 December next-actions as current. The approved visual reference is
[UI_DESIGN_SPEC.md](UI_DESIGN_SPEC.md), not the older Preview 005 brief.

## 1. Current candidate and evidence

### Candidate identity

- `mobile/preview.json`: sequence `025`, version/label `0.6.0-alpha.6`,
  `androidVariant: arm64-only`.
- `mobile/package.json` and lockfile root version are `0.6.0-alpha.6`.
- Android package: `bg.spestoslav.alpha`; minimum Android SDK: 29.
- The APK workflow and preview metadata both specify **ARM64 only**. The metadata
  helper and unit tests explicitly support `arm64-only`. The last APK artifact predates
  this metadata correction and is not the current signed preview.

### Verified artifacts and checks

| Item | Exact evidence | Result |
|---|---|---|
| Previous ARM64 APK | [GitHub run 50632296912](https://github.com/Per5on/spestoslav/actions/runs/50632296912), artifact [17368608178](https://github.com/Per5on/spestoslav/actions/runs/50632296912/artifacts/17368608178) | Built successfully; 45,539,818 bytes and ARM64-only native libraries. This artifact predates current metadata/manual-source updates; it is not the new signed preview. |\n| Current ARM64 build check | [GitHub run 50650077180](https://github.com/Per5on/spestoslav/actions/runs/50650077180), run #56 | Previous unsigned verification build passed assembly and ARM64-only native-library checks; it is not the signed preview. |
| Previous versioned ARM64 APK | [GitHub run 50653634018](https://github.com/Per5on/spestoslav/actions/runs/50653634018), run #65 | Built successfully, but predates the mobile-safe brand-mark fallback and must not be used to judge the logo fix. |
| Current versioned ARM64 APK | [GitHub run 50655051424](https://github.com/Per5on/spestoslav/actions/runs/50655051424), run #69 | Building commit `5556653111ee36f75438ee1b906d50a3a239546b`; artifact name `spestovnik-0.6.0-alpha.6-arm64-v8a`; assembly/ABI verification and upload pending. |
| Backend regressions | [GitHub run 50649697725](https://github.com/Per5on/spestoslav/actions/runs/50649697725), commit `acc363a46fb49c8da2f0d341b82839b845c189cd` | Passed under SQLAlchemy 2.0 and 2.1, including manual-batch and manual-only workflow tests. |
| Mobile verification | [GitHub run 50655177825](https://github.com/Per5on/spestoslav/actions/runs/50655177825), run #146 | Strict TypeScript, unit tests and Expo Android export passed; browser regression is testing brand-mark fallbacks with remote logo requests blocked. |
| Receipt browser workflow | [GitHub run 50647460098](https://github.com/Per5on/spestoslav/actions/runs/50647460098), run #102 | Passed receipt upload, OCR, item review, price submission, moderation and deletion. The prior failures were test-fixture/locator issues, not app behaviour. |

### Implemented in the current branch

- Receipt category is inferred from the selected store's retailer category.
- The inferred category is snapshotted on `ReceiptScan.category_code`, with migration/backfill,
  list/detail API exposure, category-aware product selection and receipt filters.
- App-open/foreground refresh is present. Android background catalogue refresh is a
  once-per-local-day best-effort task after 07:00 local device time; Android may defer it.
- Alpha.6 layout refinements, persistent category groups, removal of the obsolete manual
  catalogue refresh control, and receipt category filter selection styling are present.
- Physical Android acceptance of the Alpha.6 ARM64 APK is **verified by user confirmation** (20 December 2026). This closes the physical-device acceptance task; device model, OS version and individual test observations were not separately recorded in this handoff.
- The three-dot menu now opens a working-hours screen in all supported languages. Branch-level schema, read-only API and mobile display are implemented on the branch. A manual official-source batch covers four weekly schedules and holiday exceptions for two Велико Търново branches; Lidl's ordinary schedule remains unpublished. Migration and import are not yet applied to preview or production. See [issue #45](https://github.com/Per5on/spestoslav/issues/45).
- Product and fuel `Последна цена - DD.MM.YYYY` metadata is constrained to one line.
  Fuel-station logo matching recognizes Bulgarian and Latin retailer names and retailer codes.
  The basket and three-dot actions now share the same 44 px rounded header control styling.

## 2. Priority work remaining

### P0 — finish the preview candidate

1. Mobile run #146 is verifying the mobile-safe brand marks. Strict typecheck, unit tests and Expo Android export have passed; browser regressions are still running.
2. Keep the two-row grocery batch as a draft until its active product/retailer database
   matches are confirmed; do not publish without separate approval.
3. Produce the signed ARM64 preview through the existing alpha-signing workflow and
   inspect it before any final build decision.

### P1 — preview API and data acceptance (approval-gated)

4. **Preview API migration/deployment.** Receipt-category migration and API changes are
   committed but are not deployed to `spestoslav-api-alpha`. The Render preview service
   has auto-deploy disabled. Deploying the API and applying its migration require explicit
   approval. Production service/database remain out of scope.
5. **Database target — partially verified.** Production run [#50](https://github.com/Per5on/spestoslav/actions/runs/50639359898) wrote 2 grocery and 8 technology offers using `PRICE_PUBLISH_DATABASE_URL`, then read back all 10 exact offers through the production API. The production Render API service is configured on `main` and has `DATABASE_URL`. This functionally verifies that the publisher and production API use the same readable database for those writes. It does not expose or independently certify the Neon project/branch/database/role labels. The Alpha preview service also has `DATABASE_URL`, but its live deploy is stale (commit `28ec2a3`, 107 commits behind current branch head) and has not received the receipt migration. Do not copy connection strings or secret values into chat or docs.
6. **Price retention/fallback — open.** The latest recorded production publication run #50 published 2 grocery and 8 technology offers, but fuel renewal failed with `No usable fuel source`. The current branch uses manual transcription for Fuelo, Broshura and official retailer observations; the first grocery batch contains two T MARKET observations and has not been published. KARAI is a separately approved public-JSON API exception, but its collector is not scheduled. On `main`, the existing daily source-check and four-hour publication workflows remain configured. On `p3-a-remediation`, those workflows are disabled, the daily Kolko Struva archive-import workflow is disabled, and the 15-minute backend worker contains only the independently scheduled receipt-OCR job (the Fuelo collector has been removed). Merging this branch as-is would disable the scheduled price-check, publication and Kolko Struva import paths while preserving receipt OCR. This operational change must be explicitly accepted or replaced before merge. No production workflow or database has been changed by this branch.

### P2 — separate product/data backlog

7. **Physical Android acceptance — VERIFIED.** User confirmed Alpha.6 ARM64 physical-device acceptance on 20 December 2026. No further device acceptance action is pending. The device model, Android version and detailed observations were not separately recorded; retain this limitation in release evidence.
8. **Retailer working hours.** Branch-hours schema, read-only API, mobile screen and safe manual importer are implemented on the branch. Seven records are imported in the preview database for Велико Търново: six verified weekly schedules (42 weekday rows) and 13 holiday exceptions; Lidl's ordinary weekly hours remain unpublished. Exact branch matches were verified before import. Production is untouched. Preview API deployment and broader source coverage remain open. See [issue #45](https://github.com/Per5on/spestoslav/issues/45) and [Phase 3 plan](PHASE_3_SYNC_AND_WORKING_HOURS_PLAN.md).
9. **Manual price intake.** `scripts/import_manual_prices.py` supports groceries, technology and fuel. Sources may be Broshura or official retailer pages; prices are transcribed manually, never scraped. The importer validates HTTPS provenance, timezone-aware observation/expiry, category-specific validity, duplicate rows and active product/retailer matching. It is dry-run by default; `--apply` requires the publisher DB URL and explicit category approvals. The current grocery draft `data/manual-price-batch-2026-12-20.json` contains two T MARKET no-card prices: сирене „Дунавия“ 400 g (€4.60) and кисело мляко OLYMPUS 3.6% 400 g (€0.87), both from the brochure valid through 21 December. The catalogue UUIDs derive from source product codes 332027 and 881873. The batch is not published; active production database matching remains pending.
10. **Inventory reconciliation.** Issue #14 and the five-store PR #15 import remain a
    separate lane. Revalidate the candidate rows and current database baseline before any
    import; no shared/production import is authorized here.
11. **Receipt orphan audit.** Keep it report-only and read-only until age, object scope,
    database references and in-flight upload handling are proven. No cleanup/deletion.
12. **Feedback delivery.** Treat provider configuration and a controlled inbox delivery
    test as separate from UI/API fixture checks. Do not claim live delivery while the
    production availability endpoint is false or the provider is not verified.

### Source-use rule

- Source acquisition is manual: visit the provider page, read the displayed price, and register the observation in Спестовник. Do not create provider profiles or accounts.
- No scraping, automated extraction, crawling, undocumented API use, or bulk copying from Fuelo, Broshura, or other provider sites.
- Preserve the exact source URL and observation/expiry timestamps. Never invent prices or extend validity to compensate for missing refreshes.
- The manual importer is validation-only by default. Publishing requires explicit `--apply`, publisher DB configuration, and category approvals.
- **Permitted API exception:** KARAI's published fuel-price JSON endpoint is explicitly approved for limited automated use under its attribution, rate-limit and unit requirements. This exception does not authorize scraping KARAI pages or automated collection from other providers. KARAI collection is currently not scheduled.
- The manual importer accepting a Broshura or retailer-page URL is a provenance/validation feature; it does not authorize automated fetching, crawling, extraction or bulk copying from those sources.
- Retailer logos and opening-hours information are separate asset/data questions. Do not automatically harvest logos or synchronize opening hours from chain websites under the current source-use rule. One-time local bundling of the existing Fuelo-hosted station-logo image files is approved by the user. This is a static-asset exception only; it does not authorize price scraping, automated price collection or crawling. Preserve each image's source URL in an asset manifest.


## 2A. Kolko Struva category-price pipeline

This is a distinct category-level price feed, not the Fuelo/KARAI fuel workflow and not the manual Broshura importer.

### Source and import path

- **Source:** Kolko Struva daily public open-data ZIP archives, downloaded from `https://kolkostruva.bg/opendata_files/YYYY-MM-DD.zip`.
- **Importer:** `scripts/load_kolkostruva_prices.py`. Each archive contains retailer CSV files. The loader identifies supported chains, reads settlement identifiers, product codes, basket-category numbers and shelf/promotion prices, then aggregates the lowest shelf and promotion prices by retailer, settlement and category.
- **Category mapping:** source category numbers are mapped through Burlex product-code observations and `data/groceries/essential-1000.json`. Ambiguous or unmapped labels are excluded; the loader does not invent a mapping.
- **Retailer validation:** every retailer represented in the import must already exist in `catalog_retailers`; otherwise the import is rejected before writes.
- **Freshness/idempotency:** rows are keyed by retailer, EKATTE settlement and category. An older archive cannot replace a newer `observed_on` record. Re-importing a newer observation updates `collected_at` to the actual import time.
- **Dry run:** `--dry-run` validates the archive and, when a database URL is supplied, checks retailer registry compatibility without writing. A normal invocation writes category labels and price observations.

### Database and locality relationship

- `locality_ekatte` maps the app's canonical `inhabited_localities.id` to the five-character NSI EKATTE settlement code. The EKATTE code is unique; the mapping records its source reference and source-as-of date.
- `kolkostruva_categories` stores the source basket-category number and its mapped label.
- `category_price_observations` stores retailer code, five-character EKATTE code, mapped category, lowest shelf price, lowest promotion price, item count, source observation date (`observed_on`), collection time (`collected_at`) and source identifier.
- The category-price API resolves the requested app locality through `locality_ekatte`, then returns category offers for that EKATTE code. Mobile `categoryPricesResource` consumes this endpoint and flattens the returned categories for the grocery catalogue.
- `observed_on` is the source archive's observation date; `collected_at` is when the importer recorded it. They are distinct. Existing rows whose collection time is unknown must remain NULL rather than deriving it from `observed_on`.

### Recorded preview evidence and operational status

- The read-only preview inspection recorded **17,862** rows in `category_price_observations`, plus the `kolkostruva_categories` and `locality_ekatte` tables. This is a dated inspection snapshot, not a guarantee of the current live count.
- The preview inspection also found 1,818 store branches. The schema comparison identified that the preview's existing category-price table lacked `collected_at`; remediation preserves the existing 17,862 rows with NULL collection time rather than fabricating historical values.
- The daily GitHub workflow is `.github/workflows/daily-category-prices.yml`. It is currently disabled on `p3-a-remediation` with `if: false`. Its configured flow downloads the prior day's ZIP, runs the importer's dry-run, imports the archive and checks the public category-price API for Велико Търново (EKATTE `10447`).
- The production Render API deployment was verified live on 22 December 2026 at commit `8891451f998ef385cd615bb92cfb0799290c34f3`, whose change exposes Kolko Struva category prices on the public API. This verifies the API code deployment, not the current completeness or freshness of every returned locality/category record.
- **Merge impact:** merging this remediation branch as-is disables this scheduled archive import. Manual price intake remains a separate supported route; do not describe the Kolko Struva daily feed as active automation until its workflow is deliberately re-enabled and its source-use policy is reviewed.

## 3. Approval boundaries

- No production database writes, production publication, merge to `main`, Render production
  deployment, database rename or destructive cleanup.
- Preview API deployment and migration need separate approval.
- The alpha-signing workflow already pins the certificate fingerprint and uses the
  `alpha-signing` environment. No certificate change is proposed. A signed preview build
  has not yet been run on this exact revision; keep that separate from the unsigned
  ARM64 compile/ABI verification workflow. A certificate change would require a data-
  preserving installation strategy for locally saved receipts.
- Keep secrets out of source, logs, handoffs and chat.
- Preserve the Alpha.6 layout; do not restore an older layout or invent navigation.

## 4. Documentation reconciliation

| Document | Current treatment |
|---|---|
| `UI_DESIGN_SPEC.md` | Canonical Alpha.6 visual reference. The `Работно време` design requirement remains deferred under issue #45. |
| `PROJECT_STATUS.md` | Update its opening checkpoint to this document; older entries are historical. |
| `CODEX_HANDOFF.md` | Large historical handoff. This file is the current compact handoff; old Preview007/alpha2M instructions are not current. |
| `ACTIVITY_LOG.md` / `PROJECT_COMMUNICATION.md` | Append this reconciliation and future verified changes; do not rewrite old evidence. |
| `CHANGELOG.md` | Add Alpha.6 as the current preview; relabel the old alpha2M "Upcoming" entry as historical. |
| `FRONTEND_BRIEF.md` | Preview 005-era content is superseded by `UI_DESIGN_SPEC.md`; do not use its old tab/language/menu details as current. |
| `PHASE_3_SYNC_AND_WORKING_HOURS_PLAN.md` | P3-B mobile refresh is implemented; exact Android background execution remains best-effort. Working-hours collection/UI/monthly sync remain deferred. |
| `P3_A_FINDINGS_AND_REMEDIATION_LOG.md` | Its database-target and price-retention checks remain open. Its branch label and old run references need reconciliation with the current branch. |
| `PREVIEW_006_BACKLOG.md` | Historical backlog; only items explicitly carried into this document remain active. |

## 5. GitHub issue hygiene

- [#45 — Работно време](https://github.com/Per5on/spestoslav/issues/45): current, open, intentionally deferred.
- [#14 — inventory reconciliation](https://github.com/Per5on/spestoslav/issues/14): open, separate data lane; revalidate before import.
- [#1](https://github.com/Per5on/spestoslav/issues/1), [#8](https://github.com/Per5on/spestoslav/issues/8)
  and [#10](https://github.com/Per5on/spestoslav/issues/10) are old Preview 005/007-era
  specifications. They should be audited against current code before closure or reuse;
  they are not the current remediation checklist.

## 6. Next owner/engineering action

Engineering owns the next action: close Mobile run #146 and Android build run #69, inspect the brand-mark regression evidence, then finish the separately approval-gated signed-preview path and prepare additional manually transcribed prices for groceries, technology and fuel. Keep production schedules and database writes unchanged until the branch is reviewed and the preview is accepted.


## Price-source remediation — approved scope and current progress

The consolidated, approved decisions and acceptance criteria are recorded in
[PRICE_SOURCE_AND_FRESHNESS_REMEDIATION.md](PRICE_SOURCE_AND_FRESHNESS_REMEDIATION.md).
That document governs the Fuelo manual-only policy, KARAI public HTTPS JSON policy,
manual page-by-page Broshura inspection, timestamp meanings, price ranking,
stale-price handling and required regression evidence.

**Started on `p3-a-remediation`:**
- Removed the disabled Fuelo workflow job while preserving the independent
  `receipt-ocr` scheduled job.
- Removed `scripts/collect_fuelo.py`, `backend/app/collectors/fuelo.py` and
  `data/fuelo_station_mappings.json`.
- Removed the unconditional `fuelo-chain-reference` ranking override from
  `national_rows()`; eligible national offers are ranked by
  `observed_at`, then `collected_at`, with no `verified_at` freshness fallback.
- The manual Fuelo observation path remains permitted; this cleanup removes
  automated Fuelo API collection, not manually transcribed Fuelo observations.

**Completed since this initial status:** timestamp separation and API/mobile
propagation, source-specific freshness handling, regression coverage and fresh
backend/mobile CI. Database migration, production write, deployment, merge and
APK build remain approval-gated and have not been performed.


### Timestamp remediation — implemented; migration application pending

Migrations `0013_price_timestamp_provenance` and
`0014_category_price_collected_at` define separate observation, collection,
verification and validity fields. Ambiguous historic values remain legacy
values and are not misrepresented as current provenance. Backend APIs and
mobile models preserve the timestamps separately; **Обновено на** uses
`collected_at`, and national offers may have an unknown `observed_at`.

Backend and mobile regression suites passed on code commit
`af3760bde567f95b943d77f8338578b212959a1a`. The preview schema still requires
a safe migration baseline before these migrations can be applied; no preview
or production migration has been run.


### Source ranking and stale-price remediation

The mobile catalogue now ranks comparable observations by freshness, then
source class and price; it no longer gives a legacy Fuelo identifier priority.
Current offers outrank stale ones. National retailer references have a
seven-day last-known retention window; bundled fuel references have a 14-day
last-known window; category snapshots are current for
seven days and retained as stale up to 30 days from their source date. Expired
branch station prices are hidden while their history remains available.
Stale values are labelled **Последна известна цена** rather than appearing
current. Regression coverage for ranking and retention boundaries passed in
the backend and mobile CI runs recorded below.


**Timestamp/freshness follow-up — 21 December 2026 (interim):** The earlier backend-only pass and cancelled mobile attempt were superseded by the completed backend/mobile verification recorded below. No migration has been applied, and no deployment, merge or APK build has been performed.


### Source/timestamp remediation verification

- Fuelo automation has been removed, including the legacy daily scraper and
  refresh feed; manual Fuelo transcription remains supported.
- KARAI's public JSON collector is implemented with CC BY 4.0 attribution,
  source/collection timestamp separation, null handling and a 24-hour
  freshness limit. Methane remains excluded until a kg-based product exists.
  The collector is not scheduled.
- Source ranking, stale-price retention and the **Последна известна цена**
  UI state are implemented. Fuel references have a 14-day last-known window;
  national retailer offers have seven days; category snapshots have a
  seven-day current window and 30-day stale retention.
- Fuel validity is capped at 24 hours in both branch and national-offer APIs.
- Verification passed on commit
  `af3760bde567f95b943d77f8338578b212959a1a`: backend SQLAlchemy 2.0/2.1,
  compile/Ruff/inventory/pytest, mobile typecheck/unit tests, Expo/Android JS
  bundle and Playwright browser regression.

**Still approval-gated:** applying migrations to preview/production,
deployments, merge to main, production data writes and APK builds. None of
those actions was performed in this remediation.


### Preview database migration reconciliation — read-only comparison, 21 December 2026

**Target inspected:** Neon project `long-resonance-77491878`, preview branch
`br-soft-dust-bae0ndfr`, database `bgprices`. Production was not queried or changed
as part of this comparison.

**Migration identity:** the preview has `flyway_schema_history`, not
`alembic_version`. Its Flyway history contains only a successful baseline at
version 5 and `V6__add_price_note.sql`. There is no Alembic revision recorded.
The repository's Alembic chain is `0001_initial` through
`0014_category_price_collected_at`; it is not the migration history that created
this preview database. Therefore the preview cannot safely be treated as a clean
Alembic database, and no Alembic stamp or upgrade was run.

**Read-only data and schema findings:**

- Existing data is material: `current_prices` 3,819 rows;
  `price_observations` 4,946; `national_offers` 1,017;
  `category_price_observations` 17,862; `store_branches` 1,818;
  `products` 2,005; `catalog_retailers` 31. `price_cache` and
  `receipt_scans` currently have zero rows.
- The Home category cleanup from migration 0006 is reflected in the data:
  no Home category, retailers, products or branches remain. The retired
  `locality_postal_codes` table is absent, and the old locality/store postal
  columns are absent.
- The three branch-hours tables and their primary/foreign keys, checks,
  unique constraint and exception-date index are present. They match the
  structure declared by 0012; previously imported preview schedule data remains.
- `receipt_scans.category_code` is missing, so 0011 is not reflected in the
  preview schema.
- `category_price_observations.collected_at` is missing, despite the current
  0010 SQL defining it and 0014 adding it defensively. The table contains
  17,862 rows; do not infer collection timestamps from `observed_on`.
- Timestamp provenance is still in the pre-0013 shape:
  `current_prices` has the old `observed_at`, but no `collected_at`;
  `price_cache` and `price_observations` have their old `collected_at`,
  but no clean `observed_at`; `price_observations` has no `verified_at`;
  `national_offers` has non-null `observed_at` and `verified_at`, but no
  `collected_at`.
- The legacy schema contains extra fields not declared in the early Alembic
  migrations (for example `price_observations.currency`,
  `price_observations.created_at`, `price_observations.price_note`,
  `products.created_at/updated_at`, and denormalized branch fields).
  These are not candidates for removal; they are part of the live legacy
  contract/data and must be preserved.
- The preview has additional legacy/operational indexes and constraints.
  Existing index names and definitions were read; no indexes or constraints
  were changed.

**Reconciliation approach — proposal, not executed:**

1. Keep production out of scope. Before any preview DDL, capture a Neon
   restore point/branch and a complete schema/data-count baseline for the
   preview target.
2. Build a preview-only, preconditioned reconciliation script against the
   *observed Flyway schema*, not by blindly replaying 0001–0012. It must verify
   the expected existing tables/columns and fail closed on unexpected shapes.
3. Preserve the already-completed 0006 data cleanup; do not replay 0006 because
   it contains destructive DELETE statements. Do not drop legacy-only columns,
   tables, constraints or indexes.
4. Add the missing 0011 receipt category column and FK, with the migration's
   retailer-category backfill. The table is currently empty, but retain the
   backfill for correctness and future non-empty preview databases.
5. Add the missing category-price `collected_at` as nullable with a
   `now()` default for new rows. Leave existing 17,862 rows NULL; the source
   date `observed_on` is not a collection timestamp.
6. Verify that the existing 0012 branch-hours schema is structurally equivalent
   to the migration (including checks, FKs, primary keys and indexes), and
   verify the complete pre-0012 table/constraint contract. Only after this
   evidence is reviewed should the preview be marked at revision
   `0012_branch_working_hours`.
7. Then apply 0013 and 0014 in order. Their intended treatment is data-preserving:
   rename ambiguous legacy timestamps to explicit legacy columns; add clean
   nullable provenance columns; do not backfill observation/collection/review
   times from ambiguous legacy values. Make national-offer `observed_at`
   nullable. 0014 should be a no-op for category-price `collected_at` if step 5
   has already added it.
8. Verify row counts, legacy timestamp preservation, null semantics, defaults,
   constraints, indexes and API compatibility on preview. Do not deploy the API
   or touch production as part of this database reconciliation without separate
   approval.

**Current decision:** no database changes, migration execution, Alembic stamp,
deployment or production access were performed. The next engineering artifact
should be a reviewed, idempotent preview reconciliation script with explicit
preconditions and postcondition checks; only then should a separate preview
migration approval be requested.


### Guarded preview reconciliation script prepared — 21 December 2026

Added `backend/migrations/sql/preview_reconcile_legacy_schema.sql`
(commit `7df1440989f087ca92c5bbe728e34e594a2c3388`). It is explicitly
preview-only and is **not executed**. It uses a transaction and advisory lock,
checks the database/schema, expected Flyway baseline and V6 history, absence
of an Alembic version table, required source/target tables, the inspected
branch-hours schema markers and the current data-count fingerprint. It fails
closed if the observed target differs.

The script only proposes the confirmed missing schema effects:
- add nullable `receipt_scans.category_code`, its
  `product_categories(code)` FK with `ON DELETE SET NULL`, and the
  retailer-category backfill;
- add nullable `category_price_observations.collected_at` with
  `DEFAULT now()`, leaving all existing rows NULL.

It does not stamp Alembic, create an Alembic version table, rename legacy
timestamps, run 0013/0014, or perform any deployment. The complete 0001–0010
Alembic-vs-Flyway schema comparison and Alembic baseline design remain open.
The script's row-count fingerprint is intentionally strict and must be
re-audited if preview data changes before any separately approved execution.

**Validation status:** script content and its preconditions were reviewed
against the read-only schema results and migration source. It has not been
executed or tested against a disposable database. No database state changed.


### Full Alembic 0001–0012 versus preview schema comparison — 21 December 2026

**Read-only scope:** Compared migration source files 0001–0012 (including SQL
files for 0006–0010) against every public table's columns, indexes and
constraints in Neon preview project `long-resonance-77491878`, branch
`br-soft-dust-bae0ndfr`, database `bgprices`. No schema or data was changed.

**Migration chain confirmed:**
`0001_initial` → `0002_locality_postal_codes` →
`0003_marketplace_core` → `0004_review_workflows` →
`0005_catalog_and_freshness` → `0006_remove_home_postal` →
`0007_grocery_workflows` → `0008_technology_catalog` →
`0009_locality_ekatte` → `0010_category_prices` →
`0011_receipt_categories` → `0012_branch_working_hours`.
The actual preview history remains Flyway baseline 5 plus V6, with no
`alembic_version`; the chain above is source-code history, not proof that
these migrations ran against preview.

**Schema effects verified present:**
- Core category and retailer tables, product and branch identity fields,
  price/receipt/review tables, product barcode/media/identification tables,
  collection sources, national offers, promotions, receipt jobs, grocery
  identities/groups, technology identities/groups and locality–EKATTE
  mapping are present.
- The 0002 locality identity additions (`name_latin`,
  `municipality_code`, `region_code`) are present.
- The 0006 retirement effects are present: `locality_postal_codes` and
  the locality/store postal columns are absent; no Home category, retailer,
  product or branch records remain. Do not replay 0006: its SQL contains
  destructive DELETE statements.
- The 0007 receipt idempotency fields and unique request index are present.
- The 0008 technology tables and 0009 `locality_ekatte` table have their
  expected primary/foreign keys and uniqueness/check constraints.
- All three 0012 branch-hours tables match the migration's columns,
  defaults, primary/foreign keys, check constraints, unique exception-date
  constraint and exception-date index.

**Confirmed missing migration effects:**
- 0011: `receipt_scans.category_code` and its FK/backfill are absent.
- 0010: `category_price_observations.collected_at` is absent even though
  `0010_category_prices.sql` declares it. The table exists with its expected
  core PK, FKs, price/item/ekatte checks and place index, but appears to have
  been created from a partial/manual schema; `CREATE TABLE IF NOT EXISTS`
  cannot repair an already-existing table. 0014 also adds this column
  defensively.
- 0013/0014 are not applied: `current_prices` still has the old
  `observed_at` and no clean `collected_at`; `price_cache` and
  `price_observations` still have the legacy `collected_at` and no clean
  `observed_at`; `price_observations` has no `verified_at`;
  `national_offers.observed_at` is still NOT NULL and
  `national_offers.collected_at` is absent.

**Legacy schema deviations to preserve and explicitly account for:**
- `inhabited_localities` has extra latitude/longitude columns and indexes
  beyond 0001–0012. These are not postal columns and must be retained.
- `store_branches` has legacy denormalized fields
  (`retailer_name`, `city`, `settlement`, `locality_type`,
  `municipality`, `region`), timestamps and operational indexes. Its
  `locality_id` is nullable although 0001 declared it NOT NULL; branch
  latitude/longitude remain after 0006. Do not tighten or drop these fields
  as part of this remediation.
- `products` has `created_at`/`updated_at`, additional category/name
  indexes and a partial unique barcode index instead of the original
  non-unique barcode index. Preserve the existing uniqueness and indexes.
- `price_observations` has legacy `currency`, `created_at` and
  `price_note` fields plus additional checks/indexes. Keep them; V6 is
  recorded as adding the price note.
- `user_submissions` differs materially from 0001: the preview has
  `location_label`, latitude and longitude with coordinate/content/type
  checks, while the initial migration declared `locality_id` and
  `reviewed_at`. No later migration in 0001–0012 explains this exact
  shape. Treat this as a legacy contract to investigate, not as a column
  to add/drop blindly.
- Several constraints/indexes have legacy names or stronger/equivalent
  checks compared with the original migration names. Preserve them unless
  a later reviewed reconciliation explicitly proves a change is needed.

**Baseline conclusion:** this is a mixed legacy/Flyway/manual schema with
known, intentional and unexplained differences from the Alembic chain.
Do not run `alembic upgrade head`, do not stamp 0012 yet, and do not replay
0001–0010. The previously prepared
`backend/migrations/sql/preview_reconcile_legacy_schema.sql` addresses only
the two confirmed missing pre-0012 columns; its content has not been run or
tested against a disposable database. Before any preview DDL, the remaining
work is to resolve/document the `user_submissions` and nullable branch
locality deviations, review the script against the latest data fingerprint,
test it on a disposable branch, and define an explicit legacy-baseline
procedure that records accepted differences. Preview migration execution
still needs separate approval; production remains untouched.


### ORM compatibility and disposable-test boundary — 21 December 2026

Compared the preview schema with the current branch's SQLAlchemy mappings
(`models.py`, `marketplace.py`, `workflows.py`):
- The receipt model already expects `receipt_scans.category_code`, absent
  from preview until the 0011 additive change.
- Current-price, cache, observation and national-offer mappings expect the
  0013 provenance columns/renamed legacy timestamp fields; those are absent
  until 0013 is applied.
- Category-price mapping expects `collected_at`, absent from preview until
  the additive 0014 column.
- `StoreBranch.locality_id` is nullable in preview but non-null in the ORM
  mapping. Read-only count: 0 NULL rows out of 1,818 branches. This is a
  schema-contract difference, not a reason to tighten the column blindly.
- `UserSubmission` ORM mapping expects `locality_id`, but the preview table
  instead has legacy `location_label`/coordinate fields. The table currently
  has 0 rows and no active references were found in the API entry points
  inspected; preserve the legacy columns and explicitly decide whether to
  reconcile the ORM or add a compatible nullable column before baseline.
- The database's partial unique barcode index differs from the ORM's
  non-unique barcode index declaration. Preserve the stronger existing
  uniqueness; do not replace it as part of this migration.

A disposable-migration tool check showed that its temporary branch is created
from the project's default branch, not the named preview branch. It created
temporary branch `br-aged-forest-balmqthz` from
`br-snowy-morning-baym8iw6`; that branch was immediately discarded with
`apply_changes=false`. No SQL from the reconciliation script was run there,
and the preview branch was not changed. The tool does not expose a parent
branch selector for that prepared-migration flow, so it cannot certify this
preview-specific script against the correct source snapshot. No separate
preview-derived branch was created or left behind.

**Current validation limit:** source comparison and static script review are
complete; execution against a disposable copy of the preview remains
unverified. Do not infer that the script has passed a database execution test.


The reconciliation script's preflight is now pinned to the exact Neon
project ID `long-resonance-77491878` and preview branch ID
`br-soft-dust-bae0ndfr`, in addition to the database/history/data checks.
A read-only query on that target confirmed Neon exposes these identifiers
through `current_setting('neon.project_id', true)` and
`current_setting('neon.branch_id', true)`. This strengthens the guard
against accidental execution on production or another branch; it does not
replace a restore point or the required disposable-branch execution test.


### Preview-derived disposable reconciliation test — 21 December 2026

**Authorized test completed.** Created temporary Neon branch
`br-broad-band-bazeo0rc` directly from preview branch
`br-soft-dust-bae0ndfr` at parent LSN `0/6BCFFA0`. The branch therefore
started from the actual preview schema/data, unlike the earlier prepared
migration attempt that used the project default branch.

Executed the reconciliation statements in one database transaction on the
temporary branch. The only runtime substitution from the committed SQL was
the exact branch ID in the preflight guard (preview ID replaced with the
temporary branch ID); project ID, database, schema, Flyway history,
0012 structure and all four data-count fingerprint checks remained intact.
No application migration, Alembic stamp, 0013/0014 migration, or other schema
change was included.

**Postflight results:**
- `receipt_scans.category_code`: present, nullable, with FK to
  `product_categories(code)` and `ON DELETE SET NULL`.
- `category_price_observations.collected_at`: present, nullable, default
  `now()`.
- All 17,862 existing category-price rows retained NULL
  `collected_at`; no collection dates were fabricated.
- Receipt scans remained 0; data counts and existing category-price rows
  remained intact.
- Table descriptions confirmed the expected columns, FK, default and
  nullability.

**Isolation verified:** a separate read-only query against original preview
still showed both target columns absent and 17,862 category-price rows.
The temporary branch was deleted after verification; a subsequent branch
search returned no branch with its temporary name.

This proves the two additive reconciliation statements execute successfully
against a copy of the inspected preview schema and pass their postconditions.
It does **not** establish a complete Alembic baseline or prove that
`alembic upgrade head` is safe. The unresolved legacy ORM/schema deviations
(`user_submissions`, nullable `store_branches.locality_id`, and index
differences) remain documented. The committed SQL remains pinned to the
original preview branch and has **not** been run against preview itself.
No preview or production data/schema was changed; no deployment, merge or APK
build was performed.

### ORM compatibility and truthful Alembic baseline design — 21 December 2026

A first ORM mapping correction was committed on the remediation branch to
reflect the inspected legacy schema: nullable `StoreBranch.locality_id`,
the actual `UserSubmission` location-label/coordinate contract, locality
coordinates, denormalized branch fields and operational timestamps, product
timestamps/partial barcode uniqueness, and legacy price-observation currency,
creation time and note. These are mapping changes only; no database DDL or
data changes were made. Backend CI and a complete metadata comparison have
not yet been run against this edit.

Added
`docs/ALEMBIC_LEGACY_BASELINE_DESIGN.md` (commit
`289e5c30e4c4eafdedf6781883e1c4a928c2191a`). The design keeps the existing
`0001`–`0014` fresh-install lineage and proposes a distinct, assertion-only
legacy Flyway/V6 baseline, a dedicated forward reconciliation lineage, and a
no-op Alembic merge revision after both paths reach the same ORM-visible
contract. It explicitly rejects stamping preview at a revision whose effects
are absent and rejects replaying the fresh-install migrations against preview.

**Not yet complete:** the full ORM metadata-to-preview comparison, the
fresh-install compatibility revision, the legacy baseline/reconciliation
revisions, merge head, and tests for both migration paths. The current ORM
edit is a first compatibility pass, not a claim that every mapped schema
difference is resolved. No Alembic command, preview DDL, production access,
deployment, merge or APK build was performed.

Next safe work: complete the full metadata diff and add targeted ORM mapping
tests before writing the two migration lineages.

### Extended ORM/schema audit and Alembic graph correction — 21 December 2026

Read-only schema inspection was extended across the public application tables.
The ORM mapping pass was refined to match each VARCHAR length to the
legacy column definition, preserve NOT NULL locality coordinates and
required branch identity fields, and map price-observation currency as
PostgreSQL CHAR(3), confirmed against information_schema and the 4,946 EUR rows. The changes are in commits `a82795abae8cdb2a9a21dd83e086f0bf19dbc5fe`
and earlier ORM commits. They remain unverified by CI.

A design flaw was identified and corrected in
`docs/ALEMBIC_LEGACY_BASELINE_DESIGN.md` (commit
`544a2b2e3cc84177933fc1d0ffb2627c960313fb`): do **not** create a merge
revision joining fresh-install and legacy-preview histories. Alembic would
require both parent histories to be present, although each database follows
only one path. The design now specifies separately labelled
`fresh@head` and `legacy@head` targets and explicitly forbids unqualified
`alembic upgrade head` when both heads exist.

The audit also confirms the preview is pre-0013/0014 while the current ORM
provenance mappings represent the intended post-reconciliation contract.
That difference must be bridged by the legacy forward migration, not hidden
by a stamp. Raw SQL tables such as `current_prices`, `price_cache`, and
`national_offers` also need explicit schema-contract coverage even though
they are not represented as mapped ORM classes in `models.py`.

**Remaining:** complete metadata and raw-SQL contract diffs, inspect every
table definition registered from imported modules, add tests for the ORM
metadata and both labelled migration paths, implement the forward revisions,
and run backend CI. No Alembic command or database mutation was performed.

The ORM length/nullability alignment was extended using a full
`information_schema.columns` read. This confirmed the per-column VARCHAR
lengths and `price_observations.currency CHAR(3)` (all 4,946 current rows
contain EUR). The mappings were adjusted accordingly; no database DDL was
run.

The fresh-install provenance migration `0013_price_timestamp_provenance`
was also corrected to rebuild the two `price_observations` timestamp indexes
on the new clean `collected_at` column after renaming the ambiguous legacy
column. Its downgrade recreates those indexes against the restored column.
This migration edit has not been executed or CI-tested.


### Dual Alembic lineage and ORM contract implementation — 21 December 2026

**Implementation is present on `p3-a-remediation`. The correction batch and backend/mobile CI are complete; the actual `legacy@head` Alembic execution remains unverified.**

Changes committed on this branch:
- Labelled the original `0001_initial` root as `fresh`.
- Added `0015_fresh_schema_contract` after 0014. It aligns the fresh schema with the ORM contract, adds the missing mapped columns/indexes/constraints, and adds the ORM-compatible fields without a blanket populated-table guard. It does not fabricate source observation or collection dates. Its downgrade remains guarded.
- Added assertion-only root `1000_legacy_flyway_v6_baseline`, labelled `legacy`. It checks the database name, exact successful Flyway V5/V6 history, required tables, the pre-reconciliation timestamp layout and the known legacy-only column contract. It does not stamp an earlier Alembic revision or change application tables.
- Added `1001_legacy_price_provenance` as the legacy forward migration. It adds receipt category provenance, adds category-price collection time while leaving existing rows NULL, preserves ambiguous timestamps under `legacy_price_timestamp`, and widens legacy price-observation numeric precision from 2 to 4 decimal places.
- Corrected `0013_price_timestamp_provenance`: clean `observed_at` columns have **no server default**; only `collected_at` defaults to `now()`. This prevents a missing source observation date from being fabricated as the migration time.
- Extended ORM metadata for the inspected legacy column lengths, nullability, server defaults, indexes and checks. This includes `UserSubmission.submission_type VARCHAR(24)`, `PriceObservation.currency CHAR(3)`, nullable `StoreBranch.locality_id`, and the actual legacy `UserSubmission` location fields.
- Added offline ORM/Alembic graph contract tests and updated the PostgreSQL migration test to target `fresh@head` explicitly and compare metadata directly. Unqualified `alembic upgrade head` remains prohibited because there are two independent heads.

**Verification state:**
- The latest code commit at the time of this note is `c8564a9a076432891a1ca4d98359feaf8c9b1661`.
- Backend CI run [50872858195](https://github.com/Per5on/spestoslav/actions/runs/50872858195) was still running on commit `63edae143c2f144ad98bd71eb0c7d4ff34204ab5).
- Backend CI run [50873015397](https://github.com/Per5on/spestoslav/actions/runs/50873015397) was queued on `c8564a9a076432891a1ca4d98359feaf8c9b1661).
- Mobile verification run [50872858221](https://github.com/Per5on/spestoslav/actions/runs/50872858221) was still running on `63edae143c2f144ad98bd71eb0c7d4ff34204ab5`.
- The backend workflow executes the full pytest suite, including `test_price_refresh.py`. These runs were triggered automatically by pushes; no workflow was intentionally dispatched. The connected GitHub integration has no workflow-cancellation action, so cancellation must be performed from the GitHub Actions run page if still required.
- No migration was executed, no Alembic revision was stamped, and neither preview nor production was modified. No deployment, merge or APK build was performed.

**Legacy-path validation:** the user approved a preview-derived disposable branch test. The branch was created and deleted, but no Alembic command ran because the available execution environment had no PostgreSQL driver/CLI or network route to Neon. Do not describe `legacy@head` as tested. A future execution-capable environment must run `alembic upgrade legacy@head` on a disposable preview-derived branch. Applying migrations to preview itself remains a separate approval.



### Follow-up correction batch — 21 December 2026

The user authorized one consolidated correction batch and one new CI cycle.
The following fixes are included in a single branch push to avoid a sequence
of unnecessary test-triggering commits:

- The destructive-retirement PostgreSQL test now seeds the historical
  `0005` schema with SQL using only columns that exist at that revision.
  It no longer inserts through current ORM mappings that include later
  compatibility columns.
- The retirement test explicitly upgrades `fresh@head`; it does not use
  ambiguous unqualified `head` or run the multi-head `alembic check` command.
  Fresh PostgreSQL schema equivalence is checked in
  `test_postgres_migrations.py` instead.
- The fresh compatibility migration no longer blocks populated tables with
  a blanket emptiness assertion. Its added columns are nullable or have
  documented defaults; it preserves existing rows and does not fabricate
  source observation/collection dates.
- The legacy baseline now checks Neon runtime identity using
  `current_setting('neon.project_id')` and
  `current_setting('neon.branch_id')`, in addition to the database name,
  Flyway history and schema signature. It fails closed unless the exact
  reviewed preview project/branch is selected.

One new push is authorized to trigger the next backend/mobile CI cycle.
That backend workflow includes `test_price_refresh.py`; no additional
test-triggering commits are authorized beyond this consolidated push.
No database migration or deployment is included in this authorization.


## 2B. Readiness audit — 22 December 2026

### Decisions and merge posture
- The Kolko Struva daily archive-import workflow remains disabled on
  `p3-a-remediation`. This is intentional and accepted for the current
  candidate. Merging this branch as-is will keep that feed disabled; do not
  restore it as part of this remediation.
- The normal migration target for new installations is **`fresh@head`**.
  **`legacy@head`** is retained only for an existing Flyway/V6 database
  that specifically needs the legacy reconciliation path. The two heads are
  separate and must not be merged into one Alembic head.
- The handoff/release audit is still open for the live API data acceptance
  and bundled logo assets. No merge, deployment, migration, production write
  or APK build is authorized by this audit.

### Fuel-station logo audit
- The exact source code is `mobile/App.tsx`, not a Google favicon service.
  It contains 19 distinct image URLs under
  `https://bg.fuelo.net/img/logos/`: EKO, Lukoil, OMV, Rompetrol, Shell,
  Petrol, Dieselor, Cruise, Poweroil, Benita, VM Petroleum, Avia, Insa Oil,
  Toplivo, Ecopetrol, Eldrive, Fines, GigaCharger and PetrolGo.
- `BrandMark.tsx` shows local initials immediately, then overlays the
  downloaded image. `thumbnailCache.ts` stores a copy in the device cache
  (not in the application bundle), with a 512 KiB per-file limit, 24 MiB
  cache limit and eviction. First use still makes an external request.
- No Google favicon URL was found in the inspected app source. The earlier
  Google-favicon hypothesis is superseded by the exact Fuelo image mapping.
- User approved downloading these static logo files and bundling them locally.
  The current execution environment could not resolve external hosts, so the
  image files were not downloaded and no local logo assets were added. Keep
  the initials fallback until the assets can be obtained. When bundled,
  preserve the original source URL in an asset manifest and remove the
  runtime Fuelo requests. This logo-only exception does not change the
  manual-only Fuelo price-observation rule.

### Live category-price API and data acceptance
- Render production service `spestoslav-api` is on `main`; its latest
  live deploy is `dep-dcj7pr4s728c73cn5d4g`, commit
  `8891451f998ef385cd615bb92cfb0799290c34f3` (the category-price API
  exposure change). Deployment presence is verified; response/data acceptance
  is not.
- The API implementation returns locality ID, EKATTE code, category groups,
  retailer offers, `observed_on`, `collected_at` and source. The mobile
  mapper preserves `observed_on`, and its policy marks category snapshots
  stale after 7 days and drops them after 30 days.
- A direct request to the live endpoint could not be completed from the
  available environment because outbound DNS/network access was unavailable.
  Render request logs for `/api/v1/category-prices` over the preceding
  seven-day window contained no matching requests. Therefore no successful
  live HTTP response has been independently verified in this audit.
- Read-only preview DB snapshot: 17,862 rows, 111 EKATTE settlements,
  9 retailers and 75 categories; every row has `observed_on = 2026-12-09`.
  For EKATTE `10447` (Veliko Tarnovo), 343 rows exist; categories 12 and
  52 each have five retailer offers, all dated 2026-12-09. At the audit date
  this is 13 days old: mobile should treat it as stale but within its
  30-day retention window.
- The inspected preview database does not yet have
  `category_price_observations.collected_at`. The current API code selects
  that field, so an API instance pointed at this preview schema needs the
  approved legacy reconciliation migration before this endpoint can work.
  No such migration was applied. The production database schema was not
  accessible for an equivalent read-only check.
- **Acceptance remains open:** verify a real live HTTP 200 response, confirm
  EKATTE `10447`, category 12 and 52 offers, numeric positive prices,
  `observed_on` and `collected_at` semantics, and the expected freshness
  label. Do not infer this from deployment status or preview data.

