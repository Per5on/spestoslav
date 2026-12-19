# P3-A Findings and Remediation Log

**Repository:** `Per5on/spestoslav`  
**Working branch:** `preview/024-alpha5`  
**Baseline inspected:** `5469e4746c91523ae9a47201762815f6e2b14317`  
**Last updated:** 2026-12-19  
**Status:** Remediation B–G applied on the preview branch; database-target verification (A) remains open.

This log records the P3-A findings, changes, and validation evidence. Production activation, publication, merge to `main`, and deployment remain separate actions requiring explicit approval.

## Confirmed findings

1. The Kolkostruva category-price import is scheduled for **06:00 Europe/Sofia** and imports the previous local day's archive.
2. Category observations and online product offers are separate data streams:
   - `category_price_observations` stores category/retailer/locality observations.
   - `national_offers` stores product-specific online offers.
3. The backend API reads through its `DATABASE_URL`; publisher writes must target the intended same database for published data to appear through that API.
4. Publication database writes can commit before optional API readback. A failed readback therefore does not prove that the write failed.
5. The repository has separate `main` and `preview/024-alpha5` branches. Production deployment and scheduled publication must remain restricted to `main`.
6. The actual Neon project/branch/database/role relationship between the Render API connection and the GitHub publication connection has not yet been independently verified. No secret values were read or exposed.

## Remediation applied

### A. Database-target consistency — **open**

- The user confirmed rotating credentials and updating Render `spestoslav-api` `DATABASE_URL` and GitHub `PRICE_PUBLISH_DATABASE_URL`.
- No passwords or complete connection strings were copied into chat, logs, or source.
- **Still required:** privately verify that both connection settings resolve to the intended Neon project, branch, database, and role, and that publisher writes are visible through the API. Credential rotation and variable updates alone do not prove target consistency.

### B. Safe daily category import — **complete**

- Added pre-write validation for archive/source data and retailer registry coverage; unknown retailer codes are rejected rather than silently filtered.
- Kept dry-run validation and idempotent upsert/observation-date behavior.
- Updated the daily category workflow to use `PRICE_PUBLISH_DATABASE_URL` with SSL certificate verification.
- Added regression coverage for the import validation behavior.
- Commit: `973d17ef98fb248e10dae496edeb9f60852f724d` — `fix: validate category price imports before writes`.
- Validation at the time: focused tests **6 passed**; backend suite **177 passed, 11 skipped**.

### C. Daily 06:00 → 07:00 publication sequence — **complete**

- Added a distinct daily online-offer publication workflow at **07:00 Europe/Sofia**.
- The 07:00 job fails closed unless the expected same-day scheduled category-import run on `main` completed successfully.
- Added shared publication concurrency with the existing online publisher; retained the existing four-hour publication schedule.
- The daily publication workflow is restricted to `main`; it does not activate from preview-branch pushes.
- Commit: `7d96af3e21ede209d1a8c4f8c806cc1b340269ca` — `feat: add gated daily price publication`.

### D. Publication/readback failure semantics — **complete**

- Clarified collection, database-write, and post-commit API-readback outcomes.
- Made retry/reporting behavior explicit for the case where a write committed but readback failed.
- Preserved existing provenance, validity, cache, and fuel fallback behavior.
- Commit: `bbbe6b7` — `fix: clarify price publication failure outcomes`.

### E. Separate category and online-offer streams — **complete; no code change required**

- Verified that `category_price_observations` remains the category/retailer/locality observation store and `national_offers` remains the product-specific online-offer store.
- Verified that category-price and national-offers API paths query their respective stores independently.
- Verified that an otherwise identified offer is not rejected or renewed only because a second independent source or retailer is absent. Fuel secondary-source comparison remains a quality signal, not a blanket acceptance gate.
- No table merge or additional-source acceptance gate was introduced.

### F. Automated workflow and publication coverage — **complete**

- Added automated tests for the daily category and publication workflow schedules, timezone, branch restrictions, dry-run/import behavior, and the same-day successful-import publication gate.
- Added coverage that the existing four-hour publisher remains scheduled and the daily publication is separately gated.
- Commit: `8e12442` — `test: cover daily price workflow gates`.
- Focused tests: **3 passed**.
- Full backend suite after the change: **186 passed, 11 skipped, 1 warning**.
- Python compilation and `git diff --check` passed.
- P3-B mobile publication-window work was separately completed in commits `c152d08f6a20729e1bf2fa7ad5855a83aa8adc61` and `5469e4746c91523ae9a47201762815f6e2b14317`; the 07:00 Europe/Sofia boundary and DST behavior were covered by the mobile schedule tests. Local `npm test` and `npm run typecheck` passed.
- No physical-device checks or Android builds were performed.

### G. Branch and release controls — **complete**

- Configured `main` branch protection:
  - pull request required;
  - one approving review required, with stale approvals dismissed;
  - required status checks: `backend (2.0.*)`, `backend (2.1.*)`, and `browser`;
  - branch must be up to date;
  - administrator enforcement enabled;
  - force pushes and branch deletion disabled.
- Configured `preview/024-alpha5` protection:
  - direct pushes remain allowed;
  - no pull-request, approval, or required-status-check gate;
  - force pushes and branch deletion disabled;
  - administrator enforcement enabled.
- Existing manual Android preview-build controls and production-only scheduled workflow restrictions were preserved; no preview-push production publication or deployment was activated.
- GitHub API responses confirmed the branch-protection settings. These settings were applied directly in GitHub; no application workflow code was changed for this item.

## Remaining backlog

### A. Verify database-target consistency

1. Privately compare Render `spestoslav-api` `DATABASE_URL` and GitHub `PRICE_PUBLISH_DATABASE_URL` without sharing credentials.
2. Confirm Neon project, branch, database name, and role for each connection.
3. Confirm that the online publisher writes to the database read by the API.
4. Record the verified target relationship here without recording secrets.

No other P3-A remediation backlog items remain.

## Current non-actions and safeguards

- No secret values were read or exposed.
- No production database import or price publication was performed as part of this remediation.
- No workflow was manually dispatched or rerun as part of this remediation.
- No merge to `main`, Render deployment, or Android build was performed.
- No database rename is planned.
- Production activation and deployment remain subject to separate explicit approval.
