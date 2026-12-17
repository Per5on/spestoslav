# P3-A Findings and Remediation Log

**Repository:** `Per5on/spestoslav`  
**Working branch:** `preview/024-alpha5`  
**Baseline inspected:** `5469e4746c91523ae9a47201762815f6e2b14317`  
**Date:** 2026-12-17  
**Status:** Findings recorded; remediation not yet applied.

This log records the server-side publication and database-configuration findings established during the P3-A investigation. It is a work list, not authorization to change production configuration, publish data, merge to `main`, or deploy.

## Confirmed findings

1. The preview branch contains `.github/workflows/daily-category-prices.yml`. It schedules the Kolkostruva category-price import at **06:00 Europe/Sofia**, downloads the previous local day's archive, runs a `--dry-run`, imports using `CATEGORY_PRICE_DATABASE_URL`, and then checks the public category-price API for Veliko Tarnovo.
2. That workflow has no `environment:` declaration. Its database URL is requested as a repository Actions secret.
3. The repository is owned by a personal GitHub account. The repository environments listed are `alpha-signing` and `android-preview`.
4. The repository-level secret list contains only `PRICE_PUBLISH_DATABASE_URL`. It does not contain `CATEGORY_PRICE_DATABASE_URL`. Environment secrets, if any, are not automatically exposed to a job that does not declare the environment.
5. The inspected `main` branch workflow directory does **not** contain `daily-category-prices.yml`. Therefore the preview workflow is not currently part of the production branch's scheduled workflow set.
6. The four-hour online-price publisher is present on `main`, scheduled at minute 37 every four hours (UTC), and uses `PRICE_PUBLISH_DATABASE_URL`. It verifies results through `https://spestoslav-api.onrender.com`.
7. The daily category-price stream and online product-offer stream are distinct:
   - `category_price_observations` stores category/retailer/locality/day observations from Kolkostruva.
   - `national_offers` stores product-specific online offers.
   They are exposed through separate API endpoints and must remain logically separate.
8. The backend API uses one `DATABASE_URL` connection for its database reads. For publisher writes to appear through the live API, the relevant writer URL must target the same intended database as the Render API's `DATABASE_URL`, unless replication is deliberately designed.
9. `refresh_live_prices.py` commits publication writes before attempting its optional API readback. A readback failure can therefore fail the workflow after the database write has already committed.
10. The Kolkostruva workflow checks for skipped retailers after the import command. Because the import may already have committed, a later skipped-retailer failure does not guarantee that no data was written.
11. The latest 100 Actions runs inspected contained no run for `daily-category-prices.yml`. This is not proof that the workflow has never run; it is only the observed latest-100 result.
12. No production secret values were read or exposed. The actual Neon host/project/branch/database/role relationship between Render `DATABASE_URL` and GitHub `PRICE_PUBLISH_DATABASE_URL` remains unverified.

## Required remediation backlog

### A. Resolve database-target consistency before enabling publication

- [ ] Privately compare Render service `spestoslav-api` → `DATABASE_URL` with GitHub `PRICE_PUBLISH_DATABASE_URL`.
- [ ] Confirm Neon project, branch, database name, role, and whether the connection is pooled or direct. Do not copy passwords or complete connection strings into chat, logs, or documentation.
- [ ] Confirm that the API and online publisher target the intended same database.
- [ ] Determine and document the intended target for `CATEGORY_PRICE_DATABASE_URL`; it must also target the database read by the API if those imported observations are expected to appear on the live API.
- [ ] Only after the target is confirmed, configure the missing secret through GitHub's secure settings UI. Do not place the value in source code or commit it.

### B. Make the daily category import safe before activation

- [ ] Change the import validation flow so all required source/archive checks and retailer-coverage checks that can be performed before writing happen before the database transaction commits.
- [ ] Ensure a rejected archive or unacceptable retailer omission leaves the database unchanged.
- [ ] Keep the import idempotent and preserve the existing observation-date/upsert rules.
- [ ] Add regression tests for invalid archives, missing/unknown retailers, transaction rollback, repeat import, and preservation of newer observations.
- [ ] Preserve the current source, date, retailer, category, and locality provenance.

### C. Establish the 06:00 → 07:00 daily sequence

- [ ] Keep the Kolkostruva category import scheduled at 06:00 Europe/Sofia.
- [ ] Add a distinct daily online product-offer publication at **07:00 Europe/Sofia**, only after the 06:00 import has completed successfully for the expected source date.
- [ ] Make the 07:00 job fail closed if the expected import is absent, failed, or stale; do not publish on the assumption that the import succeeded.
- [ ] Give the daily online publisher and existing four-hour online publisher the same publication concurrency group so they cannot publish concurrently.
- [ ] Keep the category import's own concurrency control separate unless implementation analysis demonstrates a safe, explicit dependency mechanism.
- [ ] Preserve the existing four-hour publication schedule; do not silently replace it with the daily job.
- [ ] Do not add an 18:00 refresh window. P3-B's sole daily mobile publication-window boundary remains 07:00 Europe/Sofia.

### D. Make publication/readback failure semantics explicit

- [ ] Distinguish a failed collection, a failed database write, and a failed post-commit API readback in workflow reporting.
- [ ] Make retry behavior safe when a database write succeeded but API verification failed.
- [ ] Ensure API verification checks the expected publication date/window and source data, without treating a post-commit readback failure as proof that no write occurred.
- [ ] Preserve existing cache, source provenance, offer validity, and fuel fallback behavior.

### E. Keep the two price streams correctly separated

- [ ] Continue using `category_price_observations` for category/retailer/locality observations.
- [ ] Continue using `national_offers` for product-specific online offers.
- [ ] Keep the category-price API and national-offers API checks distinct.
- [ ] Do not merge the tables or require a second independent source to accept or renew an otherwise identified price. Coverage from multiple retailers may be reported as a metric, not used as a blanket per-price gate.

### F. Add automated coverage before enabling the workflows

- [ ] Test the 06:00 import / 07:00 publication dependency, including a failed or missing import.
- [ ] Test Europe/Sofia schedule behavior across summer and winter time changes.
- [ ] Test that the existing four-hour publisher remains scheduled and that shared publication concurrency prevents overlapping publication jobs.
- [ ] Test the category-price API readback for the existing expected locality/category/date conditions.
- [ ] Test publication retries after a committed write followed by failed API verification.
- [ ] Run backend tests and workflow/static validation on the selected preview branch.
- [ ] Do not make physical-device checks a development gate; target Android API 29+, ARMv7 and ARM64 through automated build/test configuration when the app build phase is approved.

### G. Branch and release controls

- [ ] Implement and validate changes on `preview/024-alpha5` first.
- [ ] Review the workflow diff and test evidence before any merge to `main`.
- [ ] Do not activate production schedules, change production secrets, publish production prices, merge, or deploy without the required explicit approval.
- [ ] Preserve the existing Render production service branch and deployment configuration unless separately approved.

## Recommended implementation order

1. Confirm database targets privately (A).
2. Fix and test import preflight/transaction safety (B).
3. Implement and test the guarded 06:00 → 07:00 sequence and shared publisher concurrency (C).
4. Clarify post-commit verification and retry behavior (D).
5. Add integration/regression coverage and validate the separate streams (E–F).
6. Present the preview diff and evidence for review before any production activation (G).

## Current non-actions

- No secret values were read, changed, or added.
- No production database was modified.
- No workflow was dispatched or rerun.
- No production schedule was changed.
- No merge to `main`, Render deployment, Android build, or publication was performed.
- No database rename is planned.
