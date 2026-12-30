# Fresh — project guide, delivery process and handoff

**Living project reference.** Updated: 30 December 2026  
**Repository:** `Per5on/spestoslav`  
**Active development branch:** `spestoslav-fresh`  
**Implementation baseline before this documentation update:** `2288018862d2921462f5133d90a55974c0a1af2c` (the subsequent commits in this documentation update are documentation-only).  
**Project status:** ACTIVE

This document is the primary continuation reference for the Fresh development line. It records the project direction, the major stages of development, the operating process, the current handoff and the checks required to accept each build. Update it after each completed build and whenever a significant owner decision changes the plan.

The detailed release-by-release change record remains in [CHANGELOG.md](../CHANGELOG.md). Do not duplicate the full changelog here.

---

## 1. How to use this guide

At the start of every continuation:

1. Read this document first.
2. Check the active branch, latest commit, open pull requests and exact-commit CI results.
3. Read the newest relevant entry in [ACTIVITY_LOG.md](ACTIVITY_LOG.md) and [PROJECT_COMMUNICATION.md](PROJECT_COMMUNICATION.md) for detailed evidence and owner decisions.
4. Read the relevant technical specification or subsystem handoff only when the task needs it.
5. Confirm the current build metadata and the previous accepted build before changing version or packaging settings.

At the end of a work session:

1. Update the current checkpoint and open items in this document.
2. Append verified work, test results, commit/PR links and blockers to [ACTIVITY_LOG.md](ACTIVITY_LOG.md).
3. Record new owner instructions, approvals, corrections and decisions in [PROJECT_COMMUNICATION.md](PROJECT_COMMUNICATION.md).
4. Continue [CHANGELOG.md](../CHANGELOG.md) for user-visible changes, grouped by the relevant build/release.
5. State who owns the next action and whether the owner needs to do anything.

A handoff is a record, not an unattended process. Do not imply that work, monitoring, a deployment or a build will continue in the background.

## 2. Project history — development from the beginning

The project evolved through multiple UI prototypes and Android previews into a full-stack Bulgarian price-comparison application. The numbered preview and APK history is preserved; do not overwrite or renumber old artifacts.

### Stage A — initial product and Android prototypes

- Established the core purpose: compare prices and find relevant shops/stations for a selected Bulgarian locality.
- Iterated on the Android interface, catalogue tabs, fuel selector, shopping list/basket, settings, language and theme options.
- Introduced the initial retailer and station directory, locality selection and category-specific catalogues.
- Tested repeated Android builds and fixed recurring emulator/native build issues. Kept historical previews and their evidence separate.
- The owner progressively approved visual decisions and required previews before selected UI/build changes. Those decisions are recorded in [PROJECT_COMMUNICATION.md](PROJECT_COMMUNICATION.md) and the historical activity log.

### Stage B — catalogue, branches and locality-aware comparison

- Expanded grocery, technology and fuel catalogue coverage and the physical branch/station directory.
- Added locality-aware search and comparison, with merchant availability scoped to the selected locality.
- Developed representative product thumbnails, catalogue groups, merchant presentation, basket comparison and the “Търговски обекти” directory.
- Added data preparation/import tooling and validation to distinguish known catalogue identities, physical branches, current prices and illustrative assets.
- Established the rule that unavailable local offers must not be fabricated and that demo/illustrative data must not be represented as real prices.

### Stage C — backend and data platform

- Consolidated the application around Expo/React Native + TypeScript, FastAPI and PostgreSQL on Neon, with services and scheduled workflows hosted through Render and GitHub Actions.
- Added database models and migrations for catalogues, retailers, branches, localities, price observations, receipts, workflows and supporting metadata.
- Built source-specific data preparation, import and publication paths, with checks for identity matching, locality coverage, currency, freshness and public API readback.
- Added background receipt processing and other worker workflows.
- Separated data concepts that must not be conflated: catalogue identity, retailer/branch availability, online offers, station prices, manual observations, demo content and receipt/OCR submissions.

### Stage D — hardening, testing and release discipline

- Added backend PostgreSQL test coverage and compatibility checks across SQLAlchemy versions.
- Added strict mobile TypeScript checks, unit tests, Expo Android export and browser-based regression workflows.
- Introduced repeatable inventory and data validation scripts, dependency/asset audits and release evidence.
- Added exact-commit verification before build claims, artifact/checksum inspection and preservation of historical APKs.
- Added operational safeguards: no shared-database test setup, no secret values in the app, no unapproved production publication, and no unapproved destructive data changes.

### Stage E — Alpha.6 and the Fresh development line

- Alpha.6 work consolidated the app into the current product direction and improved catalogue, receipt, refresh and working-hours functionality.
- A separate remediation line was used to harden the backend and mobile app. The historical Alpha.6 documents remain useful for their test evidence and decisions, but their old branch names and next actions are not the current Fresh instructions.
- The active work then moved to `spestoslav-fresh`, keeping `p3-a-remediation` as a reference baseline rather than the active development target.
- The current Fresh branch includes the cleanup merged in PR #52. The latest known branch checkpoint is commit `2288018862d2921462f5133d90a55974c0a1af2c`.
- Build 26 is the current app build checkpoint: app version `0.6.0`, Android versionCode/build number `26`, ARM64-only. The next planned build is Build 27: retain app version `0.6.0` and increment the build/versionCode to `27`.

For exact historical implementation details, test runs, release evidence and owner decisions, use [CHANGELOG.md](../CHANGELOG.md), [ACTIVITY_LOG.md](ACTIVITY_LOG.md), [PROJECT_COMMUNICATION.md](PROJECT_COMMUNICATION.md), [archived PROJECT_STATUS.md](archive/PROJECT_STATUS.md) and the archived preview/handoff documents. This section is a navigation-level history, not a replacement for those records.

---

## 3. Product and engineering principles

These principles apply unless the owner explicitly changes them:

- **Locality first.** Search and compare against the selected locality. Do not introduce GPS, coordinates, radius search or inferred proximity.
- **No invented data.** Do not invent branches, stations, prices, opening hours, availability, source provenance or successful test results.
- **Keep data meanings separate.** A retailer directory entry is not a branch; a branch is not a current price; an online offer is not a station price; demo content is not a real offer.
- **Preserve working features.** Avoid broad rewrites or compatibility removals when a focused change is sufficient.
- **Use official/traceable sources.** Record source and verification date for imported factual data. Mark uncertain or historical entries rather than silently treating them as active.
- **No destructive cleanup by assumption.** Back up first when approved; establish actual performance or correctness impact before removing records or code.
- **Protect production.** Development and preview checks must use the intended environment. Never point destructive tests or migrations at a shared/production database.
- **Secrets remain server-side.** Never put provider keys, database URLs or credentials in the mobile bundle, source control or chat.
- **Evidence before claims.** Distinguish local tests, hosted CI, APK assembly, artifact inspection, API deployment, database changes, live-data acceptance and physical-device acceptance.
- **Owner approval gates remain real.** A request to implement code is not blanket permission to mutate production data, deploy services, publish prices, merge a release or distribute an APK.

## 4. Branches, environments and versioning

### Git branches

- Active development: `spestoslav-fresh`.
- Reference baseline: `p3-a-remediation`; do not use it as the active target or modify it without an explicit instruction.
- Prefer a focused feature branch and pull request targeting `spestoslav-fresh` for substantive changes.
- Do not merge a PR or change production/default-branch state without the required owner approval.
- Confirm the actual branch and commit before editing. Never assume a local checkout is current.

### Databases and services

- The Neon development database is named `spestoslav-fresh`; this is distinct from the Git branch of the same name.
- Confirm the target project, branch and database before any database operation.
- Keep development, preview and production data separate. Never infer a database target from a service name alone.
- Read-only inspection and dry-run preparation are acceptable within the task. Database writes, migrations, imports, publication and production deployment require explicit authorization for the target environment.
- Do not expose connection strings or secret values in logs, docs or chat.

### App version convention

- Keep the user-facing app version stable across consecutive maintenance builds unless there is a deliberate release-level version change.
- Increment the integer build number and Android `versionCode` once per accepted build sequence.
- Current known checkpoint: app version `0.6.0`, build/versionCode `26`.
- Next planned checkpoint: app version `0.6.0`, build/versionCode `27`.
- Keep package identity `bg.spestoslav.alpha` and ARM64-only variant unchanged unless explicitly approved.
- Verify that `mobile/preview.json`, app configuration and artifact naming agree before packaging.

---

## 5. Standard development and build process

Every build follows the same gated sequence. A task is not “done” merely because the code was committed.

### Step 1 — plan and scope

- Record the user request and acceptance criteria.
- Identify affected mobile screens, backend routes, data/import paths, database tables, workflows, dependencies and external services.
- Identify what must remain unchanged.
- Separate code-only work from data changes, deployment, publication and packaging.
- List unknowns and ask only for decisions that materially affect implementation.

### Step 2 — inspect before changing

- Read the relevant implementation and tests.
- Trace end-to-end communication: UI → client/API → backend → database/source → response/UI.
- Check existing contracts, schema, migrations, caching and error handling.
- Check dependency versions and all direct/indirect references before removing or upgrading anything.
- Establish a baseline for performance or behavior when a measurable improvement is claimed.

### Step 3 — implement narrowly

- Work on the active Fresh development line.
- Preserve locality scoping and existing product/station semantics.
- Add or update tests alongside the code.
- For data imports, provide provenance, validation, duplicate handling, inactive/closed status handling and a dry-run where appropriate.
- Do not silently change database content as a side effect of a UI or code change.

### Step 4 — review and regression

Before committing or opening a PR:

- Review the full diff, not only the edited lines.
- Check imports, dependencies, assets, route names, schema compatibility and mobile/backend contracts.
- Run relevant backend tests, including database-backed tests where available.
- Run mobile typecheck, unit tests, Expo dependency validation and Android JS export.
- Run browser regression for affected user flows.
- Run inventory/data validators for data-related changes.
- Check SQLAlchemy compatibility jobs and PostgreSQL CI for backend/schema changes.
- Inspect test skips and warnings; record why skipped tests are not applicable or what remains unverified.
- Compare behavior against the baseline. Do not claim a performance improvement without measured evidence.

### Step 5 — PR and hosted verification

- Open a PR into `spestoslav-fresh` for substantive work.
- Wait for checks on the exact PR head commit.
- Investigate and fix failures; do not weaken assertions merely to make CI green.
- Record PR number, commit SHA, workflow run links and results.
- Do not merge until the required approval is present.

### Step 6 — data and deployment gates

Before any data or service change:

- Confirm exact target environment and scope.
- Review migration/import SQL and expected row counts.
- Prepare a backup/recovery path before destructive or difficult-to-reverse changes.
- Run dry-run and validation first.
- Obtain explicit approval before applying writes, migrations, imports, price publication or production deployment.
- After an approved change, read back the exact affected records through the intended database/API and record evidence.
- Confirm service health and API behavior after deployment. A successful deployment alone does not prove correct live data.

### Step 7 — APK build and artifact verification

- Build only after code review and exact-commit regression checks pass.
- Use the GitHub Actions Android APK workflow; do not require a local Android SDK/Gradle installation.
- Select the intended branch and confirm the build input.
- Verify workflow success, APK artifact existence, app version, Android versionCode, package ID and ARM64-only native libraries.
- Download/check the SHA-256 artifact and verify it against the APK.
- Preserve previous artifacts. Do not overwrite or relabel historical builds.
- A workflow started is not a build success. A successful APK build is not physical-device acceptance.
- Physical-device installation/upgrade and functional checks must be reported separately.

### Step 8 — close the build and hand off

Only mark a build complete when its agreed acceptance criteria and applicable checks are satisfied.

Record:
- build number, app version, package and ABI;
- source branch and exact commit;
- PR and workflow run links;
- tests and their results, including skips/warnings;
- APK artifact and SHA-256;
- database/API/deployment changes, if any;
- device acceptance status;
- known limitations and deferred work;
- owner approvals and the next action.

Then update this guide, append evidence to the activity log and update the changelog. Keep any incomplete item visibly open.

---

## 6. Production and operational release checklist

Production is a separate stage from a development build. Before a production release:

1. Confirm the owner-approved scope and target services/databases.
2. Review migrations, rollback/recovery and data compatibility.
3. Confirm required secrets and service configuration without printing secret values.
4. Verify scheduled workflows and worker responsibilities; do not enable or restore collectors/publication jobs without approval.
5. Deploy the approved commit and record the deployment identifier.
6. Verify readiness/health, critical API routes, authentication boundaries and error behavior.
7. Verify locality-scoped catalogue and price responses against known expected records.
8. Verify price provenance, currency, timestamp, freshness and expiry behavior.
9. Verify feedback delivery separately; a working form/API does not prove email delivery.
10. Verify the app against the deployed API and confirm compatibility.
11. Record production readback, monitoring window, unresolved risks and rollback decision.

Do not describe an internal preview APK as a production release or Play Store release unless that distribution actually occurred.

---

## 7. Current handoff — Build 27 implementation and release gates

**Current Fresh base:** `spestoslav-fresh` at PR base `fcfe24b677f3040fd18e30f916c8cc9e01c44d52`. **Build 27 candidate head:** `build27/implementation` at `2d8d6cdb5c4a10eac91a2a0d119a6a7948bae886`.  
**Current build metadata:** `0.6.0`, build `26`, ARM64-only.  
**Next build target:** `0.6.0`, build `27`, ARM64-only.

### Current implementation checkpoint — 30 December 2026

- PR [#53](https://github.com/Per5on/spestoslav/pull/53) is open from `build27/implementation` to `spestoslav-fresh`; it is not merged.
- Implemented in the PR branch: removed the redundant Храни/Техника locality vendor panel; added CNG/EV fuel selector modes backed by existing locality-scoped station records; exposed feedback in the three-dot menu; changed the basket icon to the secondary accent; added a 30-day local cache and category labels to Работно време.
- Added 30 BENITA official-directory branches (all currently listed entries except BENITA 17, which is marked under repair) and imported them into the development Neon branch. BENITA 22, 25 and 37 are retained even without definitive canonical locality links; their source settlement/municipality/region text remains available for Level A fallback matching. Nine BENITA rows currently have `locality_id = NULL`; no coordinates were inferred.
- Added BENITA 14 as a CNG alternative-fuel station using its official branch page. The 30 BENITA branch rows and this station record are in development Neon only; production has not been changed.
- Added three SNG listings (Варна, Добрич, Шумен) sourced from the IQ Card station directory. They are marked `THIRD_PARTY_DIRECTORY`, not official SNG confirmations; the source link is exposed through the retailer directory metadata.
- Updated `/api/v1/stores`, `/api/v1/merchant-directory` and `/api/v1/working-hours` to retain text-located branches through settlement/municipality fallback matching when `locality_id` is absent. API response locality IDs are nullable and the retailer source link is exposed.
- Работно време now uses retailer-level (chain-wide) schedules, not branch-level schedule rows. Migration 0017 creates retailer schedule, weekly-hours and exception tables, and copies the latest verified schedule per chain from the prior branch-level source record. The API applies that chain schedule to every matching branch. Six chains have a published seven-day weekly schedule; Lidl remains NOT_PUBLISHED for standard weekly hours, with only sourced holiday exceptions. Monthly stale marking remains active.
- Feedback UI/API is reachable through the menu, but live email delivery still depends on the configured Brevo sender/recipient and a controlled receipt test.
- Earlier implementation CI passed at code commit `6c8a6a2eadedd3d77392ed35544c22835d31bbde`, but it is superseded by the exact-head failures recorded below. On current head `2d8d6cdb5c4a10eac91a2a0d119a6a7948bae886`, backend run `52750743903` failed on three feedback tests still asserting the former fixed recipient `ivo77@duck.com` (232 passed, 3 failed, 1 skipped under SQLAlchemy 2.1; the 2.0 matrix job was cancelled by fail-fast after the 2.1 failure). Mobile run `52750743899` passed strict TypeScript, npm tests, Expo dependency validation and Android JS bundle export, but browser verification failed in three suites: preview007 still expects the former recipient; fuel browser test timed out waiting for the expected `1.45 €/L` result; workflow browser test could not find the exact `Добави SIM Мляко 1 L` button after 120 seconds. Other browser suites passed, including feedback menu access, working-hours cache, settings/navigation and location error recovery. These are open regression gates; investigate fixture/API/data setup and update stale recipient assertions, then rerun the full exact-head matrix.
- Repository branch archival: all 24 original refs were deleted by the owner after a local SHA comparison confirmed every original/archive pair matched. GitHub now retains all 24 `Archive/<old-name>` refs and none of the 24 original names. The exact pairs and SHAs are recorded in [docs/archive/BRANCH_ARCHIVE_MANIFEST.md](archive/BRANCH_ARCHIVE_MANIFEST.md).

### Owner-requested Build 27 scope

1. **Храни / Техника:** remove the “Магазини” heading and vendor list beneath the product search bar. Keep vendor discovery in “Търговски обекти”; do not remove or regress that directory.
2. **Горива:** expose EV and Метан as selectable alternatives. Use the existing locality-scoped alternative-fuel station data; do not fabricate fuel prices or turn charging/CNG stations into priced fuel products.
3. **Fuel network data:** include all currently listed BENITA branches except BENITA 17 (officially marked under repair); preserve published location text even when canonical locality resolution is missing. Include SNG locations from the IQ Card directory with a visible source link and third-party provenance; do not describe them as official SNG confirmations.
4. **Работно време:** keep the option in the existing three-dot menu. Schedules are chain-wide, not branch-specific. Follow the official chain webpage's schedule schema and apply the common schedule to every branch of that chain. Review monthly; do not invent hours or propagate a location-specific schedule as a chain-wide one without official support.
5. **Basket icon:** use a suitable shade from the secondary theme color, respecting light/dark theme behavior.
6. **Feedback:** expose and verify the existing feedback flow. Distinguish form/API availability from email delivery; provider delivery requires valid server-side provider configuration and a controlled receipt test.

### Clarifications and constraints already recorded

- Работно време remains in the three-dot menu. Do not move it to the main navigation.
- Do not delete “empty” records merely because they appear empty. First establish whether they affect performance or correctness; preserve/backup data before any approved removal.
- Current search code was identified as loading 344 localities and 194 alternative-fuel stations and comparing them in Python per search request. Any optimization must be measured and regression-tested; do not change locality matching behavior without a demonstrated need.
- Benita has an official station directory. Treat station status carefully and exclude entries explicitly identified as under repair.
- SNG's current official web presence does not provide a current retail-station directory. Three current directory entries (Варна, Добрич, Шумен) have been included from the IQ Card list with third-party provenance and a source link. Treat them as directory-listed, not operator-confirmed.
- Existing Работно време rows were originally captured from individual branch pages. They must be reconciled against official chain-wide schedule pages before being propagated to all branches.
- Feedback UI/API components already exist in the codebase; the remaining work includes making the flow reachable and checking the configured delivery path. Do not claim email delivery unless a controlled live test succeeds.

### Build 27 acceptance checklist

- [ ] Product vendor panel removed only from Храни and Техника; Търговски обекти remains functional.
- [ ] EV and Метан options work in Горива and return the correct selected-locality stations.
- [ ] BENITA has 30 currently listed branches in development Neon; BENITA 17 remains excluded, and 22/25/37 are retained with source text even if canonical locality links are missing.
- [ ] SNG listings remain visibly third-party sourced and link to the IQ Card directory.
- [ ] Level A locality and region matching returns branches whose canonical locality_id is missing.
- [ ] Работно време is chain-wide, follows official chain schedule schemas, and displays a clear monthly review date.
- [ ] Basket icon uses the secondary theme color in both themes.
- [ ] Feedback entry and form submission work; email delivery status is accurately reported.
- [ ] Backend/mobile tests, browser regression, data validators and exact-commit CI pass.
- [ ] Build metadata is `0.6.0` / `27`; package and ARM64 variant remain correct.
- [ ] APK and SHA-256 artifacts exist and are verified before reporting the build as complete.
- [ ] Production changes, if any, have separate approval and readback evidence.

**Current acceptance blockers:** fix the three stale feedback-recipient assertions in backend/browser tests; investigate the fuel browser fixture/result and missing grocery workflow button; rerun the complete CI matrix on the resulting exact PR head. The live Brevo inbox test is explicitly deferred to a later stage at the owner's instruction. Keep `FEEDBACK_DELIVERY_ENABLED=false`; do not hold Build 27 code/CI review open on the email test. Development Neon has been updated; no production DB write, Build 27 production deployment, merge or APK build has occurred.

---

## 8. Source-of-truth documents

| Document | Purpose |
|---|---|
| [CHANGELOG.md](../CHANGELOG.md) | User-visible changes grouped by release/build. Keep this separate and continue it. |
| [ACTIVITY_LOG.md](ACTIVITY_LOG.md) | Chronological technical work, commits, CI, deployment, data and build evidence. |
| [PROJECT_COMMUNICATION.md](PROJECT_COMMUNICATION.md) | Owner requests, decisions, corrections and approvals. |
| [PROJECT_STATUS.md](PROJECT_STATUS.md) | Historical project checkpoints; older “current” instructions may be superseded. |
| [archived ALPHA_006_REMEDIATION_STATUS.md](archive/ALPHA_006_REMEDIATION_STATUS.md) | Historical Alpha.6 remediation evidence and backlog; not the Fresh branch's current handoff. |
| [archived CODEX_HANDOFF.md](archive/CODEX_HANDOFF.md) | Historical and detailed continuation notes; follow this Fresh guide for current branch/build instructions. |
| [UI_DESIGN_SPEC.md](UI_DESIGN_SPEC.md) | Approved Alpha.6 visual direction unless a later owner decision supersedes it. |
| [FEEDBACK_SETUP.md](FEEDBACK_SETUP.md) | Feedback provider configuration and delivery verification. |

When documents disagree, apply this order: the owner's latest explicit instruction → this Fresh guide's current handoff → current branch code and exact-commit test evidence → historical documents. Record any resulting correction in the communication and activity logs.


**Feedback recipient update (30 December 2026):** The owner confirmed `ivyovchev@gmail.com` as the verified Brevo sender and fixed feedback recipient. Production Render `FEEDBACK_RECIPIENT` was updated; deployment `dep-dcqfjnnb9u1s73ckf1q0` is in progress. The Build 27 code default and setup/activity documentation now use the same recipient. Delivery remains disabled pending the controlled test; no message has been sent.


### 30 December 2026 — Build 27 exact-head review and deferred feedback test

- Reviewed PR #53 at exact head `2d8d6cdb5c4a10eac91a2a0d119a6a7948bae886`. PR remains open and unmerged.
- Backend run [52750743903](https://github.com/Per5on/spestoslav/actions/runs/52750743903): SQLAlchemy 2.1 test job failed with 3 stale recipient assertions in `tests/test_feedback.py` (expected former `ivo77@duck.com`, implementation correctly uses owner-confirmed `ivyovchev@gmail.com`); 232 passed, 3 failed, 1 skipped. SQLAlchemy 2.0 completed compile, Ruff and inventory validation, then its pytest job was cancelled by matrix fail-fast; it is not a pass.
- Mobile run [52750743899](https://github.com/Per5on/spestoslav/actions/runs/52750743899): strict TypeScript, npm tests, Expo dependency validation and Android JS bundle passed. Browser verification failed in preview007 (stale recipient assertion), fuel (10-second wait for expected `1.45 €/L` result), and workflows (120-second wait for exact `Добави SIM Мляко 1 L` button). Other browser suites passed, including direct feedback menu access, working-hours cache, settings/navigation and location recovery.
- Next code/CI work: correct the stale test expectations to the owner-confirmed fixed recipient; trace the fuel fixture/API response and grocery product/button fixture rather than merely extending timeouts; rerun the full matrix on the new exact head.
- Owner explicitly deferred the one synthetic live Brevo inbox test to a later stage. Record it as deferred, not failed or completed. Production `FEEDBACK_DELIVERY_ENABLED=false`; no test email was sent. It is not a Build 27 code/CI acceptance blocker for this stage.
- Build 27 remains candidate build metadata `0.6.0 / 27`; no APK was built, PR merged, production deployment made, or production database changed.


## Build 27 regression corrections — 2026-12-30

- Updated the three backend fixed-recipient assertions and the `preview007` synthetic browser assertion to the owner-confirmed recipient `ivyovchev@gmail.com`. This is a mock/synthetic test only; no live email was sent.
- Corrected `backend/tests/scenario_api.py`: synthetic grocery products (milk, oil, bread and rice) now receive explicit `LOCAL_SIMULATION` `GroceryIdentity` rows with their test group and source metadata, so they participate in the same catalogue identity join as other grocery products. This does not alter production catalogue data.
- Exact code revision tested: `49b3cea4f0bd9437b244ffaf7e69d52e8f77ef6c` on `build27/implementation`.
- Backend CI run `52758178263`: SQLAlchemy 2.0 — 235 passed, 1 skipped, 1 warning; SQLAlchemy 2.1 — 235 passed, 1 skipped, 1 warning. Compile, Ruff and inventory validation passed in both matrix jobs.
- Mobile CI run `52758178330`: strict TypeScript, npm tests, Expo dependency validation and Android JavaScript bundle passed. Full browser regression was still running when this note was written; its outcome is not yet verified.
- Fuel API source trace: `GET /api/v1/fuel-snapshot?locality_id=...` composes the locality's fuel products, branches, current prices and national offers in one response. The browser test requires the live fixture response to contain the expected product/price. Runtime response diagnosis remains pending until the browser run completes; no fuel application logic or timeout was changed.
- The synthetic live Brevo inbox receipt test remains deferred by owner instruction. `FEEDBACK_DELIVERY_ENABLED=false`; no real message was sent.
- No production database writes, production deployment, PR merge, APK build or price publication occurred.

## Build 27 browser verification outcome — 2026-12-30

- Mobile workflow [52758803555](https://github.com/Per5on/spestoslav/actions/runs/52758803555) completed with **failure** on PR #53 (PR head `45ad423d73541e4f5f0ce2d57ed663e451dead9c`; GitHub tested merge ref `18e7f304c479abc5e8438d1b4d9b5617936ffe8c`).
- Passed before browser execution: `npm ci`, strict TypeScript plus all npm tests, Expo dependency validation, Android JavaScript bundle export, Python browser dependencies and Playwright Chromium installation.
- Browser suites not listed as failed: `legal`, `menu`, `toolbars`. Menu evidence reports all checked menu/navigation/cache/feedback assertions true and `javascript_errors: []`; toolbar dry run passed at standard and narrow widths in six languages.
- Failed suites and observed failure points:
  - `network`: Playwright timed out after 30 seconds requesting `GET /api/v1/localities?q=Sofia`.
  - `preview007`: expected an image with accessible name ending “Символично изображение”; no matching image was present. The accessibility snapshot showed the product image named “прясно мляко”.
  - `fuel`: the test failed before requesting `fuel-snapshot`; its initial `GET /api/v1/localities?q=Sofija` timed out after 5 seconds. Therefore this run does **not** establish the fuel endpoint response or explain the prior 1.45 €/L timeout.
  - `workflows`: timed out after 120 seconds waiting for the synthetic catalogue button `Добави SIM Мляко 1 L`, despite the added `LOCAL_SIMULATION` GroceryIdentity fixture rows. The expected product is still not visible in the browser.
- Additional code-level fixture gap: `scenario_api.py` seeds grocery/preview fixtures but no fuel products, fuel branch prices or national fuel offers. The `fuel-snapshot` endpoint composes those four data collections from the fixture database. This is a separate, confirmed missing-fixture condition to correct before a meaningful fuel runtime assertion can pass; it was not the direct failure point in run 52758803555.
- Artifact `mobile-verification` (ID `18243414174`) uploaded successfully; it contains fixture logs and screenshots/proofs for legal, menu, preview007 and toolbars. The artifact is available from the workflow run page.
- `npm ci` reported 6 dependency audit findings (3 moderate, 2 high, 1 critical); package-level attribution has not yet been established.
- Backend run [52758178263](https://github.com/Per5on/spestoslav/actions/runs/52758178263) remains green: SQLAlchemy 2.0 and 2.1 each 235 passed, 1 skipped, 1 warning; compile, Ruff and inventory validation passed.
- Required next work: diagnose the fixture API locality-query latency; correct the preview007 image accessible-name assertion or rendering contract based on approved UX; seed a complete synthetic fuel product/branch/current-price dataset and verify request/response/rendering; diagnose why the grocery identity rows still do not surface in the browser. Then rerun the full browser suite on a new exact PR head.
- No production DB writes, production service changes, PR merge, APK build, fuel price publication or email send occurred. Brevo live inbox verification remains deferred; production feedback delivery remains disabled.

## Build 27 verification corrections — 2026-12-30

- Optimized `_station_matches_by_locality`: when the alternative-fuel station table is empty, cache and return an empty match map without loading every locality. This targets the isolated browser fixture's locality-search startup path.
- Corrected local-only grocery fixture metadata: blank `source_category` prevents the grocery-family classifier from replacing the explicit synthetic product labels. The fixture provenance remains `LOCAL_SIMULATION`.
- Corrected the Preview007 browser assertion to expect the actual accessible label `прясно мляко` for the demo milk thumbnail. The product thumbnail intentionally uses its product name; symbolic-image labels are used for representative artwork.
- Added a fuel API runtime trace to `test-browser-fuel.py`: it now resolves Sofia, requests `/api/v1/fuel-snapshot`, asserts a petrol product and a linked branch price of exactly 1.45 EUR/L, and writes `runtime-trace.json` before the UI timing tests.
- Correction to the previous verification note: the fuel fixture data was already seeded by `backend/tests/preview007_fixtures.py` (five fuel products and current prices across the synthetic fuel retailers). The previous statement that no fuel fixtures existed was incorrect. The prior browser failure occurred before the fuel snapshot request, at the initial locality lookup; the new trace makes the API-to-branch price path explicit.
- Latest code revision: `f8d3d996190f87bd6f5419be111bea092d8c55d9`. Backend workflow [52761026181](https://github.com/Per5on/spestoslav/actions/runs/52761026181) passed on both SQLAlchemy 2.0 and 2.1, including compile, Ruff and inventory validation.
- Mobile workflow [52761026186](https://github.com/Per5on/spestoslav/actions/runs/52761026186) passed npm tests/typecheck, Expo validation and Android JS bundle export; the full browser verification step was still running when this note was written. Its final suite outcomes and fuel trace will be recorded after completion.
- No production DB writes, production service changes, PR merge, APK build, fuel price publication or email send. Brevo live inbox verification remains deferred; production feedback delivery remains disabled.


## Build 27 locality and browser-failure investigation — 2026-12-30

- New evidence artifact from mobile workflow [52761026186](https://github.com/Per5on/spestoslav/actions/runs/52761026186), artifact ID `18245773806`, confirms the fuel preflight API trace succeeded: Sofia locality, petrol 95, `1.45 EUR/L`, LUKOIL branch, HTTP 200, source `SIMULATION`. The later fuel UI suite still failed at a subsequent locality lookup.
- The network suite's first direct `GET /api/v1/localities?q=Sofia` timed out after 30 seconds. The API server was a single local fixture process backed by the test's shared in-memory SQLite `StaticPool` connection. The preview directory then remained on its loading indicator while requesting `/api/v1/merchant-directory`; its failure was not evidence that Zora was absent from the fixture input. The workflow catalogue likewise never surfaced the synthetic milk button. These are consistent with the locality request's expensive query holding/contending for the shared fixture DB connection; the exact endpoint and response symptoms are recorded in the workflow logs.
- Corrective change committed as `c942ff7b4bb238927fcac1bd1682422180e3db08`: `search_localities` now checks indexed exact-name matches first (including Sofia/Sofija transliteration), then indexed prefix ranges using the existing functional lower-name indexes, and runs the substring fallback only when fewer than 20 prefix results exist. Prefix results retain precedence and ordering; substring matches fill remaining slots. This targets the full-table substring scan that was being executed even for complete locality names.
- Current CI for this change: mobile workflow [52765262082](https://github.com/Per5on/spestoslav/actions/runs/52765262082) and backend workflow [52765262207](https://github.com/Per5on/spestoslav/actions/runs/52765262207). At documentation time, mobile had passed npm/typecheck and Expo/Android JS bundle steps and was installing browser dependencies; SQLAlchemy 2.0 backend job had passed, SQLAlchemy 2.1 job was still running. Browser outcome remains pending; do not infer the cascade is fixed until the browser artifact confirms directory and grocery screens.
- No production database writes, production service changes, PR merge, APK build, fuel publication or email send occurred. Brevo inbox verification remains deferred and production feedback delivery remains disabled.
