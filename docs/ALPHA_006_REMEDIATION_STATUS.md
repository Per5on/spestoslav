# Alpha.6 Preview 025 — remediation status and handoff

**Last reconciled:** 21 December 2026  
**Repository:** `Per5on/spestoslav`  
**Active branch:** `p3-a-remediation`  
**Latest application revision:** `5556653111ee36f75438ee1b906d50a3a239546b` (mobile-safe brand marks with immediate local monogram fallback for fuel, grocery and technology; remote logos overlay only after successful load).  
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
6. **Price retention/fallback — open.** The latest recorded production publication run #50 published 2 grocery and 8 technology offers, but fuel renewal failed with `No usable fuel source`. The current branch now uses manual transcription for all three categories; the first grocery batch contains two T MARKET observations. No manual batch has been published. The comparison checker treats the absence of a two-retailer sample as informational, and the four-hour publication workflow on `main` already runs the diagnostic non-blocking. On `main`, scheduled source checks run daily and price publication runs every four hours; the 15-minute backend worker also contains a conditional Fuelo collector. On `p3-a-remediation`, scheduled source checks and publication are disabled, the Fuelo collector is explicitly disabled, and the receipt OCR worker remains scheduled. These are branch-only changes; merging them will stop automated price collection/publication while retaining receipt OCR. No production workflow or database has been changed.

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
  `national_rows()`; eligible national offers are now ranked by
  `observed_at` first, then verification time.
- The manual Fuelo observation path remains permitted; this cleanup removes
  automated Fuelo API collection, not manually transcribed Fuelo observations.

**Still open:** end-to-end separation and API/mobile propagation of
`observed_at`, `collected_at`, `verified_at` and `valid_until`; source-specific
freshness limits; regression tests and fresh CI. No database migration,
production write, deployment, merge or APK build has been performed as part of
this remediation start.


### Timestamp remediation — implementation in progress

The first end-to-end pass is recorded in
[PRICE_SOURCE_AND_FRESHNESS_REMEDIATION.md](PRICE_SOURCE_AND_FRESHNESS_REMEDIATION.md).
Migrations `0013_price_timestamp_provenance` and
`0014_category_price_collected_at` now define separate observation,
collection, verification and validity fields across branch, national and
category prices. Ambiguous historic values are retained as legacy data and
are not misrepresented as current provenance.

Backend submission/current/history APIs and mobile mapping now carry the
timestamps separately; the app's **Обновено на** date is based on
`collected_at`. National offers can retain a missing source observation date.
A stale Fuelo collector test was removed after CI exposed its obsolete import.

**Verification still pending:** fresh backend and mobile CI against the
post-cleanup head, PostgreSQL migration round-trip/schema check, and any
failures found there. No migration has been applied to preview or production.


### Source ranking and stale-price remediation

The mobile catalogue now ranks comparable observations by freshness, then
source class and price; it no longer gives a legacy Fuelo identifier priority.
Current offers outrank stale ones. National retailer references have a
seven-day last-known retention window; bundled fuel references have a 14-day
last-known window; category snapshots are current for
seven days and retained as stale up to 30 days from their source date. Expired
branch station prices are hidden while their history remains available.
Stale values are labelled **Последна известна цена** rather than appearing
current. Regression coverage was added for the ranking and retention
boundaries. Fresh CI against the exact current head is still required.


**Timestamp/freshness follow-up — 21 December 2026:** Cross-retailer selection now ranks freshness before source class; current-price API ordering no longer falls back to reviewer approval time; cached national retailer offers are marked last-known for at most seven days after expiry. Regression assertions were added. Backend CI passed on f923d0b564502b89385a16052b83bbaa99b43bca; mobile verification is not complete: the first run exposed an outdated expiry-boundary assertion, which was corrected; the follow-up run was cancelled during npm installation before tests ran. See [PRICE_SOURCE_AND_FRESHNESS_REMEDIATION.md](PRICE_SOURCE_AND_FRESHNESS_REMEDIATION.md). No migration has been applied, and no deployment, merge or APK build has been performed.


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
