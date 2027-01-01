# Fresh — project guide, delivery process and handoff

**Living project reference.** Updated: 31 December 2026  
**Repository:** `Per5on/spestoslav`  
**Permanent working and release branch:** `spestoslav-fresh`  
**Build 26 source baseline:** `2049033a42019a8333e4db980546dbc208e8035d`  
**Next build:** Build 27, restarted from Build 26 because the previous Build 27 candidate was rejected.  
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
- The current Fresh branch includes the cleanup merged in PR #52. The Build 26 source baseline for the next implementation is exactly `2049033a42019a8333e4db980546dbc208e8035d`. This is the source base for Build 27; the previous Build 27 candidate is rejected and must not be used as its base.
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

## 7. Current handoff — Build 27 implementation

**Permanent working/release branch:** `spestoslav-fresh`.  
**Build 26 source baseline:** `2049033a42019a8333e4db980546dbc208e8035d`.  
**Current build metadata:** `0.6.0`, build `26`, ARM64-only.  
**Next build target:** `0.6.0`, build `27`, ARM64-only.  
**Baseline decision:** Build 27 restarts from Build 26 because the previous Build 27 candidate failed acceptance. Do not continue from or inherit unapproved changes from that failed candidate.

### Owner-requested Build 27 scope

1. **Храни / Техника:** remove the “Магазини” heading and vendor list beneath the product search bar. Keep vendor discovery in “Търговски обекти”; do not remove or regress that directory.
2. **Горива:** EV and Метан are excluded from the fuel selector. Keep BENITA/SNG station directory records separate from selector choices; preserve approved source records and Level A locality provenance.
3. **Fuel network data — BENITA and SNG:** BENITA remains governed by the approved official-directory scope: include listed stations except locations officially marked under repair/closed; BENITA 17 is excluded while officially under repair. Retain BENITA 22, 25 and 37 even where canonical locality mapping is missing, preserving their textual locality information. Check existing retailer/branch records before proposing inserts. Include the approved SNG IQ Card directory entries for Варна, Добрич and Шумен. Mark each SNG entry with `THIRD_PARTY_DIRECTORY` provenance; do not describe these entries as operator-confirmed. The absence of an official SNG retail locator does not cancel the owner's inclusion decision.
4. **Работно време:** keep the option in the existing three-dot menu. The requested behavior is a static nationwide branch directory across Храни, Техника and Горива, sourced from UpHours and not refreshed dynamically on each visit. Keep source provenance internally; do not display a review date or expire schedules solely by age. Missing UpHours schedules remain unknown.
5. **Basket icon:** use a suitable shade from the secondary theme color, respecting light/dark theme behavior.
6. **Feedback:** expose and verify the existing feedback flow. Distinguish form/API availability from email delivery; provider delivery requires valid server-side provider configuration and a controlled receipt test.
7. **Dependency security:** review the Build 26 npm audit advisories and installed dependency paths. Separate shipped-runtime exposure from development/build tooling, identify fixes compatible with Expo 54 / React Native 0.81, avoid automatic `npm audit fix` and breaking upgrades without owner approval, rerun the relevant mobile checks after any approved changes, and document accepted residual risk.
8. **Shared browser-regression fixture invariant (all future builds and mainline):** the local-only scenario API must seed both `SIM Мляко 1 L` and `SIM Олио 1 L` as grocery products with `GroceryIdentity`, and keep the barcode-backed milk fixture distinct from any synthetic bread product. Preview007 attaches demo images to both products; the workflows suite also expects milk's barcode, local prices and national offers. Preserve these fixture contracts across build branches and when Build26-derived work is transposed to `main`. The Build26-derived Build27 candidate was corrected in commit `76618416648fe5f818c8ddc7a6f2922d97274c85`; `spestoslav-fresh` already carries the explicit milk identity fixture. `main` currently seeds a milk-named product, but its scenario API does not yet add the same explicit `GroceryIdentity` row. Carry the complete invariant to `main` when that line is next updated; do not merge or alter `main` as part of this task. Never weaken the browser assertions or classify fixture startup failure as an application regression.

### Clarifications and constraints already recorded

- Работно време remains in the three-dot menu. Do not move it to the main navigation.
- Do not delete “empty” records merely because they appear empty. First establish whether they affect performance or correctness; preserve/backup data before any approved removal.
- Current search code was identified as loading 344 localities and 194 alternative-fuel stations and comparing them in Python per search request. Any optimization must be measured and regression-tested; do not change locality matching behavior without a demonstrated need.
- BENITA has an official station directory. Include the approved listed branches except locations officially marked under repair/closed; BENITA 17 remains excluded while under repair. BENITA 22, 25 and 37 remain included even without canonical locality mapping; retain their textual locality information.
- Include SNG IQ Card directory entries for Варна, Добрич and Шумен with `THIRD_PARTY_DIRECTORY` provenance. These are third-party directory records, not operator-confirmed retail stations. Do not infer operator confirmation from the official SNG site.
- The working-hours data previously inspected was not a complete national chain schedule. Do not present locality-limited or unpublished hours as a verified nationwide list.
- Feedback UI/API components already exist in the codebase; the remaining work includes making the flow reachable and checking the configured delivery path. Do not claim email delivery unless a controlled live test succeeds.

### Build 27 acceptance checklist

- [ ] Product vendor panel removed only from Храни and Техника; Търговски обекти remains functional.
- [ ] EV and Метан remain excluded from the Горива selector; approved BENITA/SNG directory entries remain visible separately.
- [ ] BENITA scope follows the approved exceptions: BENITA 17 excluded while under repair; BENITA 22, 25 and 37 retained with textual locality information even if canonical locality mapping is absent.
- [ ] SNG IQ Card entries for Варна, Добрич and Шумен included with `THIRD_PARTY_DIRECTORY` provenance, not operator-confirmed status.
- [ ] Работно време remains in the three-dot menu and displays verified static UpHours branch schedules with source links; no visible review date or age-based expiry.
- [ ] Basket icon uses the secondary theme color in both themes.
- [ ] Feedback entry and form submission work; email delivery status is accurately reported.
- [ ] npm dependency advisories are reviewed and remediated or explicitly accepted with runtime/tooling reachability rationale; Expo 54 compatibility is preserved unless a breaking upgrade is separately approved.
- [ ] Shared browser-regression harness invariant is preserved for every future build: deterministic isolated fixtures, both synthetic grocery products with `GroceryIdentity`, unchanged milk barcode/price/offer assertions, and all seven suites executed. This is not Build27-only; carry the same correction to `main` when Build26-derived work is transposed there, under the normal review/approval process.
- [ ] Backend/mobile tests, browser regression, data validators and exact-commit CI pass.
- [ ] Build metadata is `0.6.0` / `27`; package and ARM64 variant remain correct.
- [ ] APK and SHA-256 artifacts exist and are verified before reporting the build as complete.
- [ ] Production changes, if any, have separate approval and readback evidence.

### Current Fresh branch checkpoint — 1 January 2027

**Latest commit:** `cbd372eb43604520c5f99306fd80af1c209d90d4` (`fix: update dependencies`), pushed to `spestoslav-fresh`. The branch was rebased onto remote commit `50452b7` before the successful push.

**Coordinated mobile dependency remediation**
- Updated the dependency override set together, rather than treating `tar` as an isolated package: Expo, React Native, Expo Font, `cross-spawn`, `ua-parser-js`, `terser`, nested `js-yaml` and `ws`, plus `tar@8.2.4`. The lockfile was regenerated and installed under Node `v24.24.0`.
- Installed tree verification confirmed Expo CLI resolves `tar@8.2.4` through the override.
- `npx expo install --check`, `npx tsc --noEmit` and the complete `npm test` script chain completed successfully. The preview-metadata test prints the intentional ARM64-only rejection for a 32-bit ABI and subsequently reports its checks passed; the owner clarified this is the expected rule, not a defect requiring a code change.
- `npx expo export --platform android` completed successfully: 112 assets, one Android Hermes bundle (3.04 MB in Expo output) and `dist/metadata.json` (7.32 KB). A subsequent `ls -lh` confirmed both output files exist.
- The latest `npm audit --omit=dev` result is **26 moderate vulnerabilities, zero high**. The remaining advisory paths are primarily in the Expo/Glob dependency chain. Runtime reachability and acceptance of the residual findings remain open; do not describe the audit as clean.
- The dependency commit was pushed successfully. At the last local status check, tracked files were clean and local HEAD matched `origin/spestoslav-fresh`; the backup directory and accidental untracked file `../tatus --short` remain untouched.
- No APK/native build, production change, database write, deployment or release was performed. A read-only check of GitHub push workflow runs and commit statuses for this commit returned no runs/status entries; hosted exact-commit CI is therefore not evidenced yet.

**Current next-build state:** Build 27 implementation and acceptance remain open. The dependency update is a maintenance/security step on the Fresh branch; it does not by itself complete the Build 27 product scope or change the documented target metadata (`0.6.0`, build/versionCode `27`, ARM64-only).

### Build 26 verification checkpoint — 31 December 2026

The following checks were run by the owner in a temporary detached worktree at the exact Build 26 source commit `2049033a42019a8333e4db980546dbc208e8035d`. The permanent `spestoslav-fresh` checkout and branch were not changed by these checks.

**Passed locally**
- Mobile `npm ci` completed; `npm run typecheck` passed.
- `npm test` completed with exit code 0; the model, dependency, barcode, search, font, grocery grouping, comparison, vendor totals, cache, receipt, category, sync, catalogue, category-price, network, error and thumbnail checks passed. The ABI error printed by the preview-metadata test is an expected negative assertion; the test reported success.
- `npx expo install --check` reported dependencies up to date.
- `npx expo export --platform android` completed and produced the Android JavaScript bundle.
- Backend `PYTHONPATH=. pytest -q`: **225 passed, 11 skipped, 1 warning** using the temporary worktree's Python 3.13 virtual environment and SQLAlchemy 2.1.10.
- `python scripts/validate_inventory.py` reported 1,597 seed branches, 33 retailers in registry, 26 represented retailers, 5,291 canonical localities and zero duplicate branches. The owner explicitly excluded the single unmatched locality from verification; it is not an open finding.

**Not run / not verified**
- The 11 backend skips comprise 10 tests requiring a disposable PostgreSQL database and one real OCR fixture requiring Bulgarian Tesseract data. No shared or production database was used.
- Local Android APK/native assembly was not run in this worktree.
- Browser regression did not reach any browser suite. The runner generated synthetic fixtures, then its isolated API process exited during startup.

**Browser harness diagnosis**
- `mobile/scripts/verify-browser.py` is the intended self-contained runner. It starts an isolated fixture API on port 8774 and a static web server on port 8775, then invokes seven suites: legal, menu, network, preview007, fuel, toolbars and workflows.
- Startup fails in `backend/tests/preview007_fixtures.py` while attaching images to exact-name products `SIM Мляко 1 L` and `SIM Олио 1 L`; the milk lookup returns `None`.
- `backend/tests/scenario_api.py` imports the grocery catalogue, creates synthetic oil, bread and rice, but does not create synthetic milk. Neither exact `SIM` name appears in `data/`. The failure is therefore a missing synthetic fixture dependency, not evidence that the app's grocery refresh fails to restore catalogue products.
- Result: all seven browser suites are **not run** (blocked at fixture API startup), not seven application test failures. Build 26 source was not modified to work around this.
- Preserve the distinct fuel regression paths: the station-price test explicitly selects **Бензин 95** and checks its `1.45 €/L` fixture; the separate online-offer test leaves the default **Автогаз** selection active and checks an LPG offer at `1.87 €/L`. Do not conflate these assertions.

**Dependency audit**
- `npm ci` summarized 20 vulnerabilities (15 moderate, 4 high, 1 critical). A subsequent `npm audit --omit=dev` report listed 35 (30 moderate, 4 high, 1 critical); the discrepancy is unresolved and must be reconciled.
- `npm ls` confirmed affected installed paths including `cross-spawn`, `glob`, `js-yaml`, `minimatch`, `node-forge`, `tar`, `terser`, `ua-parser-js` and `ws`, across Expo CLI/Metro, React Native and React Native Web dependency trees.
- The dependency paths are known, but this inspection did not establish vulnerable-code reachability in the shipped Android runtime. No `npm audit fix`, lockfile change, package upgrade or Expo upgrade was performed. Build 27 must complete the approved security review before release acceptance.

No application source, test fixture, lockfile, database, production service, workflow schedule, branch pointer or APK was changed by this verification session. The Android web export generated temporary `mobile/dist` output in the disposable worktree; browser evidence/logs were written under `/tmp/spestoslav-build26-browser`.

**Hosted CI evidence review (exact Build 26 source SHA, with workflow-context qualification)**
- Android preview packaging run [52780646667](https://github.com/Per5on/spestoslav/actions/runs/52780646667) completed successfully from `build27/implementation` at source SHA `2049033a42019a8333e4db980546dbc208e8035d`. APK assembly, ARM64-only native-library inspection and upload all passed. Artifact `Spestovnik-0.6.0-build26-arm64-v8a` is 14,617,430 bytes; GitHub reports artifact archive SHA-256 `8ab8160906696b44a88d60bf4fb073b69c316fb466b77ae0fc49082af8dfcf86`. This verifies packaging/ABI, not physical-device acceptance.
- Backend hosted run [52779814962](https://github.com/Per5on/spestoslav/actions/runs/52779814962) passed both SQLAlchemy matrix jobs. Each pytest step passed with 235 passed, 1 skipped and one Starlette/httpx deprecation warning. The SQLAlchemy 2.0 job also passed compileall, Ruff and inventory validation; those three steps were conditionally skipped in the SQLAlchemy 2.1 job. This was the PR merge-result workflow context, not a stand-alone push run for the baseline SHA.
- Mobile hosted run [52779814785](https://github.com/Per5on/spestoslav/actions/runs/52779814785) passed dependency installation, strict TypeScript plus unit tests, Expo dependency validation, Android JavaScript export, browser-test dependencies and Playwright setup. The browser runner then failed before any browser suite started because the local fixture API exited during startup. All seven browser suites are **not run**, not application failures. This was also a PR merge-result workflow context, not an isolated baseline checkout.
- The corrected shared fixture is present on `spestoslav-fresh` in commit `0278e24b147efa1fc9cfe53ad8e5117415ce2db0`; the Build26-derived candidate correction is recorded in commit `76618416648fe5f818c8ddc7a6f2922d97274c85`. Keep milk as the barcode-backed synthetic product, bread as a separate product, and preserve explicit local-only `GroceryIdentity` records. The same invariant must be carried to `main` when that branch is next updated; no immediate merge or `main` mutation is authorized by this record.
- Overall Build26 evidence: local mobile/backend checks passed with the documented skips and warning; hosted backend matrix passed; hosted mobile pre-browser checks passed; APK packaging and ARM64 inspection passed; browser regression remains unverified because fixture startup prevented the suites from executing. Do not label the complete Build26 verification as fully green.

**Current owner dependency:** none remains for the BENITA/SNG inclusion decisions recorded above. Implementation and verification remain open. No production DB write, production deployment, price publication, merge or APK release is implied by this planning document.

---

## 8. Source-of-truth documents

| Document | Purpose |
|---|---|
| [CHANGELOG.md](../CHANGELOG.md) | User-visible changes grouped by release/build. Keep this separate and continue it. |
| [ACTIVITY_LOG.md](ACTIVITY_LOG.md) | Chronological technical work, commits, CI, deployment, data and build evidence. |
| [PROJECT_COMMUNICATION.md](PROJECT_COMMUNICATION.md) | Owner requests, decisions, corrections and approvals. |
| [archived PROJECT_STATUS.md](archive/PROJECT_STATUS.md) | Historical project checkpoints; older “current” instructions may be superseded. |
| [archived ALPHA_006_REMEDIATION_STATUS.md](archive/ALPHA_006_REMEDIATION_STATUS.md) | Historical Alpha.6 remediation evidence and backlog; not the Fresh branch's current handoff. |
| [archived CODEX_HANDOFF.md](archive/CODEX_HANDOFF.md) | Historical and detailed continuation notes; follow this Fresh guide for current branch/build instructions. |
| [UI_DESIGN_SPEC.md](UI_DESIGN_SPEC.md) | Approved Alpha.6 visual direction unless a later owner decision supersedes it. |
| [FEEDBACK_SETUP.md](FEEDBACK_SETUP.md) | Feedback provider configuration and delivery verification. |

When documents disagree, apply this order: the owner's latest explicit instruction → this Fresh guide's current handoff → current branch code and exact-commit test evidence → historical documents. Record any resulting correction in the communication and activity logs.


## Owner correction and consolidated Build 27 decisions — 1 January 2027

This section supersedes conflicting older wording elsewhere in this document and in historical PR descriptions. The owner's latest explicit decisions take precedence.

### Operating branch and identity
- The only active commit/development branch is `spestoslav-fresh`. Build 26 is the source baseline in this branch's history; do not switch work to `build27/rebuild-from-build26`.
- Product/display name: **Спестовник** (artifact branding uses **Spestovnik**). The GitHub repository remains `Per5on/spestoslav`; Expo slug remains `spestoslav`; Android application ID remains `bg.spestoslav.alpha`. Do not rename the repository, slug, package/application ID or signed app identity as part of Build 27.
- Build 26 metadata is app version `0.6.0`, build/versionCode `26`, ARM64-only. Build 27 target is app version `0.6.0`, build/versionCode `27`, ARM64-only. The APK artifact naming follows the established `Spestovnik-0.6.0-build26-arm64-v8a` convention with build number 27. Do not introduce an `alpha.N` version suffix.

### Weekly automatic price-check reminder and sources
- The owner-requested workflow is a **weekly in-app reminder for the automatic price-check routine**. It is not a requirement for the owner to perform manual price entry every week. Do not describe recurring price checks as manual field work.
- Record the reminder cadence as weekly. The app reminder/automatic check must be verified as implemented before claiming it is active; current disabled GitHub collection workflows are not proof that the in-app reminder exists.
- **Fuelo is the fuel-price source.** Preserve source provenance, observed/collected timestamps and validity/freshness rules.
- Do not scrape, crawl, parse HTML/JSON-LD or call undocumented provider endpoints. The reminder requirement does not by itself authorize a scraping implementation or price publication.
- `scripts/import_manual_prices.py` and `docs/MANUAL_PRICE_ENTRY.md` describe a legacy/manual batch-import utility only. They are not the approved weekly reminder or automatic check implementation.

### Fuel directory and selector
- **EV and Метан are excluded from the fuel selector.** Keep the five conventional choices only. This does not authorize deleting BENITA/SNG directory entries or their provenance.
- Price checks: weekly in-app reminder for the automatic price-check routine; Fuelo is the fuel-price source. Do not label the recurring check as manual entry.
- Keep BENITA directory entries visible and current from its official directory. Exclude BENITA 17 while officially under repair; retain BENITA 22, 25 and 37 even without canonical locality mapping, preserving their source locality text.
- Keep SNG IQ Card directory entries for Варна, Добрич and Шумен with `THIRD_PARTY_DIRECTORY` provenance; do not label them operator-confirmed.
- Level A locality resolution must preserve and use source locality/settlement text and progressively broader municipality/region context when canonical locality IDs are absent. Do not drop valid station records solely because `locality_id` is null, and do not fabricate an exact locality match from ambiguous region-only text. Keep locality scoping and report the matched level/provenance.

### Working hours
- Работно време is a static nationwide branch directory grouped under Храни, Техника and Горива in the existing three-dot menu. Bundle schedules locally; do not fetch/update schedules dynamically on each screen visit and do not add a locality selector.
- **UpHours is the verified working-hours source**: `https://bg.uphours.com/`. Link directly to the relevant UpHours source page. Keep source provenance internally, but do not display a review date or expire a schedule merely because it is 3–6 months old. If a schedule is absent from UpHours, show it as unpublished/unknown; never invent hours or silently promote another source to verified.
- Current implementation gap: `WorkingHoursScreen.tsx` currently contains only the three category entry links and chain counts. It is not yet the required branch-level nationwide directory and must not be marked complete.

### Merchant directory data and pagination
- The committed seed contains 30 BENITA branches (BENITA17 excluded while under repair) and three SNG IQ Card branches. SNG retains `THIRD_PARTY_DIRECTORY` provenance and must not be described as operator-confirmed.
- The seed and offline snapshot retain source-text locality rows with null canonical IDs via `locality_match_scope=SOURCE_TEXT`; preserve city/settlement, municipality, region and address. Do not force a false canonical match.
- Merchant directory browsing must expose category and retailer filters before pagination so a retailer cannot be hidden behind the first 100 rows of another category.

### Other approved Build 27 decisions
- Remove the Магазини heading/vendor list beneath the product search in Храни and Техника only. Keep Търговски обекти and its directory working.
- Basket icon uses a suitable secondary-theme colour in both light and dark themes.
- Feedback form/API is enabled and reachable. Brevo is configured server-side; sender and recipient are both `ivyovchev@gmail.com`. Keep `FEEDBACK_DELIVERY_ENABLED=false` until a separately approved controlled delivery test. Do not expose or record the API key.
- Shared browser fixtures retain the barcode-backed synthetic milk, separate bread/oil/rice identities and existing assertions; this is a cross-build invariant, not a Build-27-only fixture.

### Packaging and verification gate
- Build 27 is not blocked by a missing naming decision: the target metadata and identity are already specified above. The reason it is not ready is that `mobile/preview.json` still declares build 26, the product-scope changes and data reconciliation remain incomplete, and hosted checks must be run against the exact final commit before packaging. The previous successful mobile/backend workflow runs are evidence for their own SHAs only, not for a later tip.
- Do not change `mobile/preview.json` to 27 until the implementation is accepted for the Build 27 sequence. Do not claim exact-head CI until workflows report success for the exact commit. APK assembly, artifact inspection and physical-device acceptance are separate gates.


## Current checkpoint — 1 January 2027 (remaining pre-build checks)

The latest completed mobile browser workflow is [run 53172529852](https://github.com/Per5on/spestoslav/actions/runs/53172529852), which passed mobile type/unit checks, Android JavaScript export and all configured Playwright browser suites on code commit `73bbafbd71c61fae4ea4b8b63e07b7c8ba6099c5`. Later branch commits recorded documentation; this workflow is not evidence for a newer application-code SHA.

**Completed in this session**
- Locality search received a synthetic SQLite performance/plan probe (5,291 locality rows, 1,597 branch rows; median 8–9 ms, P95 8.5–12.3 ms for tested terms). This does not substitute for the actual repository fixture/data benchmark.
- Feedback navigation and code paths were inspected; automated mocked provider tests exist. Delivery remains disabled and no live email was sent.
- Dependency audit state and weekly reminder implementation were checked and recorded in `ACTIVITY_LOG.md`.

**Still open before Build 27 acceptance**
- Actual-data SQLite query-plan and latency verification.
- Advisory-by-advisory npm review and runtime/tooling reachability assessment; latest recorded production-dependency audit has 26 moderate, zero high findings, not a clean audit.
- Controlled live feedback delivery test, only after separate owner approval.
- Weekly in-app reminder for the automatic price-check routine; not implemented.
- Exact-final-commit hosted checks, then approved APK assembly, artifact/SHA-256 verification and physical-device acceptance as separate gates.

**Deferred by owner:** nationwide bundled branch-level UpHours schedules are a future implementation phase, not a current pre-build blocker. The present three-category UpHours directory must not be represented as a complete branch schedule dataset.

No APK, database write, production deployment, price publication or release was performed in this check session. Continue only on `spestoslav-fresh`; keep Build 26 metadata until Build 27 implementation is accepted.


### Follow-up finding — weekly reminder implementation boundary (1 January 2027)

- The existing `spestovnik-catalog-sync` Expo background task performs daily catalogue synchronization for the saved locality. It is not a price-source check and must not be reused or described as one.
- `.github/workflows/daily-price-checks.yml` has its source-check job explicitly disabled (`if: false`); it is not an active automatic collector. No workflow was enabled or dispatched.
- The mobile app currently has no local-notification dependency, notification permission/configuration, reminder UI or weekly reminder scheduler. A proper in-app reminder therefore needs a separate Expo-compatible notification implementation and explicit user-facing permission/enablement handling. It must not trigger collection or publication.
- No code, dependency, Android permission, workflow or production setting was changed in this follow-up inspection. See the latest `ACTIVITY_LOG.md` entry.


### Owner clarification — offline price-source check (1 January 2027)

- Fixed reminder schedule: every Monday at **07:00 EET**; no user-configurable schedule.
- If the device is offline at that time, it must automatically run the **price-source check** when connectivity returns. Merely refreshing prices already published to the app does not satisfy this requirement.
- This behavior is accepted but not implemented. The app still has no reminder/notification scheduler or reconnect retry queue.
- Critical source-service blocker: the existing disabled checker uses KARAI for fuel and webpage-fetch/HTML parsing collectors for grocery/technology. The refresh script reuses those collectors. Neither is the approved Fuelo source workflow. The inspected repository contains no Fuelo API adapter or server endpoint that can execute an authorized source check. Prior project notes record that Fuelo API access required a key not available at that time.
- Do not enable the disabled workflow or route the app to these collectors. First establish the authorized Fuelo integration and server-side source-check endpoint; then implement a durable, idempotent pending-check/retry flow and the fixed Monday reminder. Keep checking separate from publication.
- No code, dependency, lockfile, notification permission, workflow, database, production service, price or APK was changed while confirming this requirement. Details are in the latest ACTIVITY_LOG.md entry.


### Correction — Fuelo workflow is manual visit–see–record (1 January 2027)

The preceding note about a required Fuelo API integration is **superseded and incorrect**. Fuelo is a manual-observation source: visit the public Fuelo site, inspect displayed prices and record observations in Спестовник. No API connection, key, adapter, scraping or automated collection is wanted. The weekly task covers the entire fuel chain across localities, not just the selected locality. It is due Monday at 07:00 EET; if offline, keep it pending and surface it when connectivity returns so the user can perform the visit–see–record task. The repository's archived source policy already states these rules. The actual outstanding app work is the dedicated mobile recording workflow and the fixed weekly reminder with offline-pending behavior. The Fuelo source registry has been corrected to `MANUAL_VISIT_SEE_RECORD_ONLY`. See the latest ACTIVITY_LOG.md entry.
