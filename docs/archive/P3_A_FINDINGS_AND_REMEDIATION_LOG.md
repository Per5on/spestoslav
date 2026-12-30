# P3-A Findings and Remediation Log

**Repository:** `Per5on/spestoslav`  
**Working branch at reconciliation:** `p3-a-remediation` (this log's original analysis baseline was `preview/024-alpha5`)  
**Baseline inspected:** `5469e4746c91523ae9a47201762815f6e2b14317`  
**Last updated:** 2026-12-19  
**Status:** Import/publication implementation is present on the preview branch; production publisher-to-API readback is functionally verified for groceries/technology; exact Neon identifiers, active Kolkostruva production import, governmental fallback, fuel-source continuity and non-blocking comparison gate remain open.

**Current continuation:** see [Alpha.6 consolidated remediation status](ALPHA_006_REMEDIATION_STATUS.md).
The database-target and source-retention checks below remain open; the older run #45
observation is historical evidence, not the current mobile verification result.

This log records the P3-A findings, changes, and validation evidence. Production activation, publication, merge to `main`, and deployment remain separate actions requiring explicit approval.

## Important product and data-retention rule — price validity

**Do not make live retailer comparison a prerequisite for retaining or publishing otherwise valid prices.**

- Keep the latest valid brochure prices, including prices published in Kolkostruva, available until a newer batch has been populated.
- Preserve and respect each price's publication date and expiration/validity period. Do not discard a still-valid previous batch merely because a newer batch has not arrived yet.
- Live retailer verification/comparison is optional and is not a priority when another valid source is available.
- The governmental source is the authoritative alternative source already identified for this workflow. Use it as the alternative evidence source rather than treating missing live retailer matches as a reason to suppress valid prices.
- A zero-match result in the live comparison/coverage check is a diagnostic or quality signal; by itself it must not invalidate, remove, or block publication of still-valid brochure/Kolkostruva or governmental-source prices.
- Any automated gate that currently treats live comparison as mandatory must be reviewed against this rule before being used as a publication blocker.

This rule is a product requirement and must be carried forward in implementation, testing, operational handoffs, and future changes to price publication.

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

### A. Database-target consistency — **partially verified**

- The user confirmed rotating credentials and updating Render `spestoslav-api` `DATABASE_URL` and GitHub `PRICE_PUBLISH_DATABASE_URL`.
- No passwords or complete connection strings were copied into chat, logs, or source.
- Production run #50 on 20 December wrote 2 grocery and 8 technology offers through `PRICE_PUBLISH_DATABASE_URL` and read back all 10 exact offers through `https://spestoslav-api.onrender.com`. Render confirms the production API service is on `main` and has `DATABASE_URL`; this functionally verifies the publisher-to-production-API data path.
- **Still required:** privately confirm the exact Neon project, branch, database and role labels, and separately verify the preview service target. Do not expose credentials.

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

## Live-comparison gate correction — NOT COMPLETE

The earlier wording in this log incorrectly described the live-comparison gate as
non-blocking. Current code and production workflow evidence do not support that claim.

- `scripts/verify_price_coverage.py` returns exit code 1 when a category has no
  two-retailer comparison sample or the comparison values do not match.
- The active main-branch workflow
  `.github/workflows/refresh-price-publication.yml` runs this checker as a final
  step without `continue-on-error: true`; it can therefore mark an otherwise
  successful publication run as failed.
- The branch-only `.github/workflows/daily-price-publication.yml` has the same
  blocking behaviour. It is not deployed/active on `main`.
- Production run [#50](https://github.com/Per5on/spestoslav/actions/runs/50639359898)
  on 20 December reported groceries with 2 active offers but 0 comparable
  products/localities; the checker failed. Technology comparison passed with
  8 active offers, 1 comparable product and 4 localities.
- This diagnostic must be made non-blocking and covered by tests. It must not
  delete, invalidate, or suppress valid single-source offers or category prices.

## Current production evidence

- Production publication run [#50](https://github.com/Per5on/spestoslav/actions/runs/50639359898)
  successfully wrote 2 grocery and 8 technology national offers and verified
  all 10 exact offers through the production API. This functionally confirms
  the publisher's configured database is readable by the production API for
  those writes; it does not independently identify Neon project/branch/database
  labels.
- The same run failed its fuel refresh with `ValueError: No usable fuel source`.
  Fuelo approval and credentials were unset. The independent source-check run
  [#34](https://github.com/Per5on/spestoslav/actions/runs/50507840070) had
  successfully found 17 KARAI observations across 6 chains on 19 December.
  The failed 20 December refresh did not publish new fuel observations.
- The Kolkostruva daily import workflow is present on `p3-a-remediation` only;
  there is no corresponding active workflow on `main`. Its importer upserts
  by retailer/EKATTE/category and will not replace a newer observation with
  an older archive, but production retention has not been demonstrated by a
  successful scheduled import.
- No current workflow evidence demonstrates the governmental-source fallback.
- The Alpha preview Render service has auto-deploy disabled and its latest live
  deploy is commit `28ec2a3`, which is 107 commits behind the current
  `p3-a-remediation` head. Receipt migration `0011_receipt_categories`
  is not deployed there.

## Current workflow observation

- GitHub Actions run **#45** on `main` completed the category refresh/report step and the fuel refresh/verification step successfully, then failed at **Verify production comparisons**.
- The displayed comparison report showed groceries with 2 active offers but 0 comparable products/localities; technology comparison passed.
- In light of the price-validity rule above, this live-comparison failure is not, by itself, evidence that valid published prices should be removed or blocked. It must be assessed separately from whether the latest valid brochure/Kolkostruva and governmental-source prices remain available and within their validity periods.
- The run output shown so far does not establish whether the category refresh retained/published the expected latest valid price batch, nor does it complete database-target verification (A).

## Remaining backlog

### A. Verify database-target consistency

1. Privately compare Render `spestoslav-api` `DATABASE_URL` and GitHub `PRICE_PUBLISH_DATABASE_URL` without sharing credentials.
2. Confirm Neon project, branch, database name, and role for each connection.
3. Confirm that the online publisher writes to the database read by the API.
4. Record the verified target relationship here without recording secrets.

### B. Verify price retention and source fallback against the product rule

1. Inspect the successful **Refresh approved categories and report coverage** step output from run #45.
2. Confirm the latest valid brochure/Kolkostruva batch remains available until a newer batch is populated, with publication and expiry dates respected.
3. Confirm governmental-source prices remain usable as the alternative authoritative source.
4. Confirm that live retailer comparison is diagnostic/optional and cannot suppress otherwise valid prices solely because no comparable live offers were found. **The automated comparison gate has now been made non-blocking; this does not by itself prove brochure/governmental-source retention.**

Remaining P1 work: verify exact Neon target identifiers privately; activate and validate the Kolkostruva import only after approval; identify and test the governmental-source fallback; restore a reliable fuel-source path; and make live-comparison reporting non-blocking with regression coverage. No production merge, scheduled import or deployment is implied.

## Current non-actions and safeguards

- No secret values were read or exposed.
- No production database import or price publication was performed as part of this remediation.
- No workflow was manually dispatched or rerun as part of this remediation.
- No merge to `main`, Render deployment, or Android build was performed.
- No database rename is planned.
- Production activation and deployment remain subject to separate explicit approval.
