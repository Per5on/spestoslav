# Price-source and freshness remediation

**Status:** Approved remediation plan; source cleanup, timestamp pipeline, source ranking, stale-price policy and KARAI API path implemented. Release/production-readiness checks remain open.  
**Branch:** `p3-a-remediation`  
**Scope:** Price-source provenance, timestamp semantics, source ranking, stale-price handling and release regression checks.

This document records the agreed decisions and is the implementation checklist. It does not authorize a merge, production database write, deployment or APK build.

## 1. Source collection policy

### Fuelo
- Fuelo is a manual-observation source only. Visit the public site, read the displayed station prices and enter the observations into Спестовник.
- Do not call Fuelo APIs, scrape pages, automate collection or schedule Fuelo collection.
- Remove the Fuelo API collector, its runner, mappings and workflow references.
- Retain generic HTTP dependencies only where other application features require them.

### KARAI
- Use the public HTTPS JSON endpoint `https://karai.bg/api/fuel-prices`; it is available without an API key.
- KARAI's published Fuel Index methodology states that its data may be quoted and republished under CC BY 4.0 with attribution and a link. Credit **KARAI Fuel Index** and link to `https://karai.bg/fuel-prices/indeks`.
- Preserve source units: A95/diesel/LPG in EUR per litre; methane in EUR per kilogram. A `null` price means unavailable, never zero.
- The current Спестовник fuel catalogue supports five grades and has no methane/kg product, so the collector deliberately does not map methane into a per-litre grade. Add it only with explicit product and unit support.
- Preserve KARAI's `fetchedAt` as source observation time; record our own retrieval/publication time separately as `collected_at`. Expire the daily source observation after 24 hours.
- Validate the response as live, timezone-aware, same-day data; issue one API request per collector run. Do not scrape KARAI pages.
- Automated publication workflows remain disabled; this API path is not on a recurring schedule.

### Broshura and retailer sources
- Broshura brochures are inspected manually page by page. Capture prices from every page, even though the app's brochure preview may show only page one.
- Official retailer pages may also be inspected manually.
- No scraping or automated PDF extraction. Do not create accounts on source websites.
- Preserve brochure validity dates and source/page references independently of the date the price was inspected and recorded.

## 2. Timestamp contract

Keep these timestamps distinct end-to-end (database, importer, API and mobile model):

| Field | Meaning |
|---|---|
| `observed_at` | When the source says/displays that price was valid or observed; nullable when unknown. |
| `collected_at` | When the application/user retrieved or transcribed the price. Always recorded. |
| `verified_at` | When a reviewer approved/verified the observation. |
| `valid_until` | End of the price's validity window; nullable only where the source/category contract permits it. |

Rules:
- Never substitute one timestamp for another.
- Never invent a source observation date. If absent, keep `observed_at` unknown and record `collected_at`.
- API responses must preserve the timestamps needed by clients; mobile mapping must not turn approval time into an observation or collection time.
- The one date shown to users for the refresh label is `collected_at`, displayed as **Обновено на** / **Updated on**.
- A brochure validity period is not a collection timestamp; API retrieval time is not necessarily the source's observation time.

## Implementation progress — timestamp pipeline

The first timestamp-remediation pass is implemented on `p3-a-remediation`:

- Migration `0013_price_timestamp_provenance` separates source observation,
  collection and verification times for branch prices, submissions, price
  history and national offers.
- Ambiguous legacy values are retained in `legacy_price_timestamp` columns.
  They are not backfilled into `observed_at` or `collected_at`, because the
  previous write path mixed those meanings and the original meaning cannot be
  established reliably.
- New branch-price submissions now store the supplied source time in
  `observed_at` and the actual submission time in `collected_at`; approval
  time remains `verified_at`.
- Current-price, submission, history and national-offer APIs expose the
  separate fields and the validity end. National offers may omit
  `observed_at`; the collection time is still recorded.
- Migration `0014_category_price_collected_at` adds the separate collection
  time to kolkostruva category-price snapshots. The loader refreshes it when
  importing a snapshot. Existing rows without a known collection time remain
  undated rather than borrowing `observed_on`.
- Mobile catalogue mapping keeps source observation and collection dates
  separate. The **Обновено на / Updated on** display uses `collected_at`,
  including category-level prices and individual fuel stations. It no longer
  substitutes `verified_at` for the displayed refresh date.
- Added backend and mobile regression assertions for distinct timestamps,
  missing source observation dates and collection-date display.

The Fuelo-only automation cleanup is complete:
- Removed `backend/app/collectors/fuelo.py`, `scripts/collect_fuelo.py`,
  `scripts/fuelo_daily.py`, and the empty Fuelo mapping.
- Removed the Fuelo job from the worker workflow and the Fuelo feed from
  `scripts/refresh_live_prices.py`; no workflow references to Fuelo
  collection remain. Manual Fuelo observations are still supported.
- Removed/updated obsolete Fuelo collector tests and refresh fixtures.

The KARAI public JSON path is implemented and covered by tests:
- `scripts/collect_karai_fuel_offers.py` validates live same-day API data,
  timezone-aware `fetchedAt`, supported A95/diesel/LPG values, nulls,
  duplicate/unmapped providers and the 24-hour validity window.
- SQL publication preserves source `fetchedAt` as `observed_at`, records
  local collection time separately as `collected_at`, and keeps
  `verified_at` separate. Attribution points to the KARAI Fuel Index.
- Methane remains intentionally unmapped because the app has no kg-based
  catalogue product; no EUR/kg value is treated as EUR/litre.
- The API collector is not on a recurring schedule; publication workflows
  remain disabled pending separate approval.



The source-ranking and stale-display pass is now implemented in mobile:
- Within a retailer, newer source observations win; collection time is the
  fallback when source observation time is unknown. Source class is a
  secondary tie-break, followed by price.
- Current offers beat stale offers. Exact branch/national offers outrank
  category-level estimates when freshness is comparable. Collection dates do
  not, by themselves, make an exact price "indicative".
- Expired national retailer offers are retained for at most seven days; fuel
  references are retained for at most 14 days as **last known**. Older values
  are dropped from active display.
- Category snapshots are current for seven days, retained as stale for up to
  30 days from source `observed_on`, then removed from active display.
- Expired branch station prices are hidden; the history record remains.
- Added regression coverage for newer-versus-older observations, stale versus
  current offers, stale retention boundaries and source ranking without the
  legacy Fuelo marker.



## 3. Price selection and source precedence

- Among eligible, non-expired observations for the same product/branch, freshness is the primary ranking criterion.
- Remove unconditional priority for `verified_by == "fuelo-chain-reference"`; that identifier alone must never outrank a newer valid observation.
- Source reliability/selection may be a secondary criterion, but it must be explicit, documented and based on actual source quality and usage—not a hard-coded legacy identifier.
- Apply consistent rules to manual Fuelo observations, KARAI, Broshura, official retailer sources and other registered sources.
- Missing timestamps must not be fabricated or silently treated as newer than known timestamps.
- Add regression cases for competing sources, newer versus older observations, ties, missing timestamps, verification status and validity boundaries.

## 4. Stale-price policy

Use these initial freshness windows consistently in the API and mobile catalogue:

| Price class | Current window | Last-known retention |
|---|---|---|
| Manual fuel station price (Fuelo; future KARAI station data) | Until explicit `valid_until`; manual fuel validity is capped at 24 hours. If source observation time is unknown, the 24-hour limit starts at collection. | Hidden from active station prices at expiry; historical observation remains in history. |
| National fuel reference (including bundled chain estimates) | Until explicit `valid_until`; if the source only supplies an observation timestamp, that timestamp is the expiry boundary. | Up to 14 days after expiry, labelled last known. |
| National online retailer offer (Broshura/official retailer evidence) | Until explicit `valid_until`; importer validity is capped at 31 days for groceries/technology. | Up to 7 days after expiry, labelled last known. Branch prices are hidden at expiry. |
| Kolkostruva category-level grocery snapshot | 7 days from source `observed_on`. | Up to 30 days from source `observed_on`. |

Rules:
- Current prices outrank stale prices. Stale values may be shown only as **last known**, never as current.
- After the last-known retention window, remove the value from the active catalogue view; historical records remain available through history/provenance.
- For category snapshots, `observed_on` controls source freshness; `collected_at` is the displayed refresh date. A re-import does not make an old source snapshot fresh.
- If `observed_at` is unknown, use `collected_at` only as the freshness fallback. Never use `verified_at` as a proxy for freshness.
- A missing collection timestamp means no refreshed-on date can be shown. Do not borrow the source date or approval date.
- Do not invent dates to satisfy freshness rules.

## 5. Production-readiness checks

- Verify JWT audience enforcement in the actual production configuration; do not infer safety from code defaults.
- Reconcile migrations against the actual preview schema before any preview deployment; production schema and secrets remain untouched absent separate approval.
- Verify API/mobile timestamp compatibility and backwards compatibility.
- Verify source attribution, units, validity and collection timestamps.
- Confirm removal of Fuelo automation does not disable receipt OCR or unrelated scheduled jobs.
- Keep production deployment, production writes, merge and APK build approval-gated.

## 6. Required regression evidence

1. Backend unit/integration tests for timestamp semantics, source ranking, freshness limits and validity boundaries.
2. API contract tests proving `observed_at`, `collected_at`, `verified_at` and `valid_until` survive serialization without substitution.
3. Mobile tests proving **Обновено на** uses `collected_at` for all applicable product/fuel prices.
4. Cross-source tests proving a newer eligible price beats an older Fuelo chain-reference row, while explicit source reliability rules remain deterministic.
5. Workflow validation proving Fuelo collection is absent and receipt OCR remains independently scheduled.
6. Fresh backend and mobile CI against the exact release-candidate commit.

## 7. Implementation order

1. Remove Fuelo automated collector, runner, mapping and workflow job.
2. Trace the existing timestamp schema and importer paths; implement `collected_at` end-to-end without conflating it with `observed_at` or `verified_at`.
3. Expose timestamp fields in the API and update mobile refresh-date mapping.
4. Correct source ranking and implement explicit stale-price policy.
5. Add regression tests, run CI and update the remediation handoff with exact commit/test evidence.

**Out of scope for this work:** production changes, merges, deployments, APK builds, source-site accounts, scraping and automatic Fuelo collection.


### Follow-up audit — 21 December 2026

A code-level audit found three gaps where implementation did not yet match the approved rules:

- Cross-retailer product selection used source class before freshness. It now compares current/stale status, then source observation time (falling back to collection time only when observation is unknown), and only then source class and price. This prevents an older exact offer from displacing a newer category snapshot solely because it is an exact offer.
- Current-price API ordering used verified_at as the final fallback. That fallback has been removed; unknown observation and collection timestamps remain undated rather than being made to look fresh by approval time.
- Cached national retailer offers now remain available for up to seven days after expiry as explicitly stale/last-known values. Offers older than that window are dropped from active catalogue data. Collection date remains the displayed refresh date; stale status is separate.

Regression assertions were added for freshness-first cross-retailer selection and national-offer stale retention. Backend CI passed on commit f923d0b564502b89385a16052b83bbaa99b43bca (including SQLAlchemy 2.0/2.1 matrix). The first mobile verification run exposed an outdated expiry-boundary expectation in the catalogue-sync test; the assertion was corrected. The follow-up run was cancelled during dependency installation before tests ran, so no mobile pass is claimed yet.

## Verification on current branch head

- Commit: `af3760bde567f95b943d77f8338578b212959a1a`.
- Backend CI passed with SQLAlchemy 2.0 and 2.1, including compile, Ruff,
  inventory validation, migrations and pytest.
- Mobile CI passed type-checking, unit tests, Expo dependency validation,
  Android JavaScript bundle verification and Playwright browser regression.
- These checks do not apply migrations or deploy services.

