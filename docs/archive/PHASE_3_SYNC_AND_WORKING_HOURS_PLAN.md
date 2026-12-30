# Phase 3 — Synchronization and Retailer Working-Hours Plan

**Status:** P3-B implemented; P3-C and P3-E implemented on branch; P3-D preview schema/data applied; API deployment and broader source coverage remain open  
**Branch reviewed:** originally `preview/024-alpha5`; current implementation rechecked on `p3-a-remediation`  
**Prepared:** 2026-12-16  
**Scope:** Price synchronization, app-open refresh, and retailer working hours  
**Implementation status (20 Dec 2026):** App-open/foreground refresh and best-effort daily Android catalogue sync are implemented. Branch-hours ORM schema, additive migration `0012_branch_working_hours`, read-only API and mobile screen are implemented on `p3-a-remediation`. The additive `0012` schema and manually verified data batch are applied to the preview database only: seven branch records, six complete weekly schedules (42 weekday rows), and 13 holiday exceptions. Lidl's weekly hours remain unpublished. Production is untouched. A monthly offline source-freshness report is scheduled for the 6th in `Europe/Sofia`; it does not scrape or write to a database. The schedule becomes active only if this workflow reaches the default branch. Broader source coverage and actual monthly manual verification remain open.

**Current task list:** [ALPHA_006_REMEDIATION_STATUS.md](ALPHA_006_REMEDIATION_STATUS.md). P3-B is implemented. P3-C data/API and P3-E UI are implemented on the branch; P3-D has seven imported preview records; preview API deployment, broader source coverage and monthly manual source review remain open.

## 1. Goals

1. Refresh published prices on a daily schedule targeted at **07:00 Europe/Sofia**.
2. Revalidate prices when the app is opened and when it returns to the foreground, without hiding usable cached data or generating unnecessary repeated requests.
3. Keep Android background synchronization as a best-effort supplement, not the authority for exact timing.
4. Add branch-specific working hours for all retailer chains for which reliable official webpage data is available.
5. Refresh working-hours source data monthly on the **6th**, preserving provenance and stale-data visibility.
6. Make working hours accessible from the app's three-dot menu, with Bulgarian UI text.

## 2. Current implementation findings

### 2.1 Mobile synchronization

Inspected files:

- `mobile/src/catalog/backgroundSync.ts`
- `mobile/src/catalog/useCatalog.ts`
- `mobile/src/catalog/catalogData.ts`
- `mobile/src/catalog/cache.ts`
- `mobile/src/catalog/priceSchedule.ts`
- `mobile/App.tsx`

Observed behaviour:

- `useCatalog.ts` listens for React Native `AppState` transitions and increments a resume revision when the app returns to `active`. This causes the selected category to load again.
- A cold app start also loads the selected category through `useCatalog`.
- Product snapshots are cached in AsyncStorage. Product cache reuse is currently permitted for up to six hours; the hard maximum cache age is seven days.
- Local catalogue resources use a ten-minute freshness window, with a special published-price-window policy for online grocery and technology offers.
- The app warms other categories after the selected category has loaded.
- `backgroundSync.ts` registers one Android task with a 60-minute minimum interval. The task refreshes all three category catalogues for the saved locality.
- The Android task is best-effort. The operating system controls when it actually runs; it is not an exact 07:00 alarm.
- The current background task is Android-only and is disabled in simulation mode.

### 2.2 Server-side price schedules

Inspected workflows:

- `.github/workflows/refresh-price-publication.yml`
- `.github/workflows/daily-category-prices.yml`
- `.github/workflows/daily-price-checks.yml`
- `.github/workflows/backend-workers.yml`

Observed behaviour:

- Price publication currently runs every four hours, on the default `main` branch.
- The daily Kolkostruva category-price import is scheduled at 06:00 Europe/Sofia, on `main`.
- Daily source checks run separately.
- The four-hour publication schedule should not be replaced by a once-daily schedule without a separate product decision. Fuel and other sources may benefit from the existing more frequent publication.
- GitHub scheduled workflows run from the repository's default branch. The selected preview branch does not receive scheduled workflow runs merely because its workflow file contains a schedule.

### 2.3 Retailer and branch data

Inspected files:

- `backend/app/models.py`
- `backend/app/workflows.py`
- `backend/app/main.py`
- `mobile/src/catalog/MerchantDirectoryScreen.tsx`
- `mobile/src/navigation/OverflowMenu.tsx`
- `mobile/src/navigation/AboutScreen.tsx`

Read-only inspection of the named Neon preview database found 31 active retailers:

- Fuel: EKO, Insa Oil, LUKOIL, OMV, Petrol, Rompetrol, Shell.
- Groceries: ABC Market, BILLA, BulMag, Burlex, CBA, Fantastico, HIT Max, Kaufland, Klasiko, Lidl, METRO, Mini Mart, ProMarket, T MARKET, Моят магазин.
- Technology: Ardes, Jar Computers, Plasico, Plesio, Techmart, Technomarket, Technopolis, Вали, Зора.

The `catalog_retailers` table has a retailer name, category and optional website URL. The `store_branches` table has branch address and locality. At the time of this baseline review, neither table stored opening hours. The branch now adds separate schedule, weekly-hours and date-exception tables. The working-hours API reads these records per locality; the mobile overflow menu is connected to a dedicated screen. The migration remains unapplied to any live database.

Some retailer records do not have a website URL. A complete and reliable official-hours source therefore cannot be assumed for every active retailer.

## 3. Proposed changes

### P3-A — Daily 07:00 price publication target

**Proposal**

- Add a dedicated server-side daily publication/refresh schedule targeted at `07:00 Europe/Sofia`.
- Keep the existing four-hour publication workflow unless source-coverage and operational evidence supports a separately approved cadence change.
- Ensure the daily run covers the approved grocery, technology and fuel sources, while retaining each source's existing independent failure handling and publication validation.
- Keep the existing daily Kolkostruva import ordered before the 07:00 publication run, or make the 07:00 workflow explicitly wait for and validate the daily import.
- Use the existing dedicated publication database credential and category/source approval controls. Do not copy secrets into workflow files.
- Keep the schedule on the default branch once the corresponding changes are approved for release; a schedule added only to the preview branch will not run automatically.

**Expected outcome**

- A predictable daily publication cycle targeted at 07:00 Bulgarian local time.
- Daily category-price data is available before the publication/verification step consumes it.
- Existing four-hour refresh coverage is preserved.
- Workflow reports show collection, publication and API verification outcomes independently for each category.

**Dependencies and safeguards**

- Verify that `PRICE_PUBLISH_DATABASE_URL` and `CATEGORY_PRICE_DATABASE_URL` point to the intended current database before any live publication change.
- Preserve the existing one-source-is-sufficient acceptance policy. A missing second retailer must not block an otherwise eligible price.
- Do not let one source failure erase valid cached or published prices from another source.
- Prevent overlapping daily and four-hour publication runs using concurrency controls or a shared publication lock.

### P3-B — App-open and foreground price revalidation

**Proposal**

- Retain the existing foreground transition listener; do not add a second competing listener.
- Add a per-category/per-locality last-successful-refresh marker, keyed to the API base URL and data schema version.
- On cold open and foreground return, display cached data immediately, then revalidate prices when the category/locality cache is stale or the daily 07:00 publication window has changed.
- Ensure an explicit app open can request a revalidation even if the app was left open across the publication window.
- Coalesce concurrent requests and use the existing bounded timeouts, response validation and stale-data fallback.
- Avoid forcing every catalogue endpoint on every render or every tab switch.
- Keep the Android background task as a best-effort safety net. Do not describe it as a guaranteed 07:00 execution.

**Expected outcome**

- Users see the last usable prices immediately while a refresh runs.
- Opening the app triggers a freshness check and updates prices when newer data is available.
- Returning from background refreshes data when needed.
- Repeated app-state events do not cause duplicate requests or unnecessary network traffic.
- A failed refresh leaves valid cached prices visible with their original observation dates.

**Acceptance checks**

- Cold start with fresh cache: cached data appears and no redundant full refresh occurs.
- Cold start with stale cache: cached data appears first, followed by a refresh.
- Foreground return after a new publication window: refresh is requested.
- Repeated foreground transitions during an in-flight request: only one equivalent request is active.
- Offline open: cached prices remain visible and are not given a new observation date.
- Locality switch: data from one locality is never shown as if it belongs to another.

### P3-C — Working-hours data model and source provenance

**Status: implemented on `p3-a-remediation`; migration not applied.**

**Implemented**

Add branch-level opening-hours storage rather than one generic opening schedule per retailer.

A suitable normalized design is:

1. A weekly schedule keyed to `store_branches.id` and weekday, with opening and closing times, closed/unknown state, and support for overnight hours.
2. A date-specific exception table for public holidays, temporary closures and special opening hours.
3. Provenance fields on each schedule or source record: official source URL, fetched timestamp, source update/effective date where published, and parser/source identifier.
4. A status that distinguishes verified, stale, unavailable and not-published information.

Do not infer missing hours from another branch, another chain, a general chain description or a third-party listing. Do not represent unknown hours as 24/7.

**Expected outcome**

- The app can show different hours for branches of the same chain.
- Holiday exceptions can override the ordinary weekly schedule without destroying it.
- Users can distinguish official current hours from stale or unavailable information.
- The source of each published schedule can be traced and rechecked.

**Data migration safeguards**

- Additive migration only; do not rename or replace existing databases or tables.
- Existing retailer and branch rows remain unchanged.
- New schedule records are optional; branches without verified hours remain explicitly unknown.
- No default opening hours are inserted for existing branches.

### P3-D — Monthly official-hours collection on the 6th

**Status: partially prepared.** Manual source transcription and an offline monthly freshness-report workflow are implemented; actual manual source rechecking, broader coverage and the default-branch activation remain open.

**Remaining proposal**

- Create a dedicated monthly collection workflow scheduled for day 6 at a defined time in `Europe/Sofia`.
- Start from the active retailer and branch inventory, then map each retailer to its official store-locator or branch-hours page.
- Parse branch-specific weekly hours and published special-date exceptions where available.
- Validate branch identity using stable source IDs where possible; otherwise use a reviewed match based on retailer, locality and address.
- Store source URL and retrieval timestamp for every imported schedule.
- Keep the last verified schedule when a source is unavailable or parsing fails; mark its freshness state instead of deleting it.
- Produce a coverage report: branches checked, schedules updated, unchanged, missing, stale, ambiguous matches and parsing failures.
- Use an explicit allowlist of official sources. Third-party sources require separate review and must not silently replace official data.

**Expected outcome**

- A monthly refresh attempt on the 6th.
- A traceable audit of which chain/branch schedules were checked and updated.
- No loss of previously verified hours when a retailer website is unavailable.
- A clear list of retailers for which no official online hours are published or reliably extractable.

**Important limitation**

The monthly schedule currently generates a source-freshness review report only. It does not fetch retailer pages, scrape data, or update database rows. A person must manually revisit the official source pages, transcribe changed hours and approve the batch. The workflow schedule runs only from the repository default branch; this branch-only workflow will not execute on its cron until an approved merge. Some official pages may only expose a locator interface, load data dynamically, or publish temporary holiday hours separately. Those cases require source-specific handling and explicit coverage reporting.

### P3-E — Working-hours entry in the three-dot menu

**Status: implemented on `p3-a-remediation`; data availability depends on applying migration and importing verified records.**

**Implemented**

- Add a Bulgarian menu entry, provisionally labelled `Работно време`, to the existing overflow menu.
- Open a dedicated screen grouped by category, retailer and locality/branch.
- Show branch name/address, weekly hours, applicable special-date exceptions, source freshness and an official-source link.
- For a branch with no verified hours, show a clear Bulgarian unavailable/not-published state rather than invented hours.
- Reuse the existing branch directory data and add hours through an additive API response or dedicated endpoint.
- Keep the existing `Търговски обекти` placement in About unless a separate approved requirement changes it.

**Expected outcome**

- Users can reach chain and branch opening hours directly from the three-dot menu.
- Hours remain associated with the correct branch and selected locality.
- Users can open the source page to verify details.

## 4. Source feasibility example

The official Technopolis store page publishes branch-specific weekly schedules. The Silistra branch is listed as:

- Monday–Friday: 10:00–19:30
- Saturday: 10:00–19:00
- Sunday: 10:00–18:00

Source: https://www.technopolis.bg/stores

This is evidence that a branch-level official source exists for at least one technology chain. It is not evidence that all 31 retailers expose equivalent machine-readable data. Each chain requires an individual source review before a collector is approved.

## 5. Proposed implementation order

1. **P3-A schedule design:** define the 07:00 workflow and dependency on the daily category import; verify connection targets before any live publication change.
2. **P3-B mobile freshness design:** add deterministic refresh markers and regression tests around app-open, foreground and stale-cache behaviour.
3. **P3-C additive schema/API:** add branch-hour and exception storage plus read-only API exposure.
4. **P3-D source coverage:** implement and validate official retailer sources incrementally; publish a coverage report before enabling the monthly workflow.
5. **P3-E UI:** add the Bulgarian overflow-menu destination and branch-hours presentation.

Do not combine all five changes into one large release. Each stage should have its own tests and reviewable preview.

## 6. Verification and acceptance criteria

### Price synchronization

- Schedule resolves to 07:00 Europe/Sofia through both winter and summer time.
- Daily category import completes or reports a clear failure before dependent publication.
- Existing four-hour publication is not unintentionally disabled.
- No schedule relies on hidden or unverified database targets.
- App-open and foreground refresh work with cached, stale, expired and offline data.
- Observation dates are not advanced by cache reuse.
- Duplicate requests are coalesced and locality data is isolated.

### Working hours

- Every displayed schedule has a branch identity and source URL.
- Weekly schedules support closed days, overnight periods and different weekend hours.
- Special-date exceptions override weekly hours only for their applicable dates.
- Missing or ambiguous source data is not guessed.
- Monthly workflow runs on the 6th in `Europe/Sofia`.
- A failed source fetch never deletes the last verified schedule.
- Coverage and parsing failures are reported.
- The overflow-menu screen is accessible and all app-facing text is Bulgarian.

### Evidence required before release

- Automated unit and integration test results.
- Migration validation against a disposable preview database.
- API contract tests for branch-hours responses.
- Workflow dry-run and schedule syntax validation.
- Android physical-device checks for cold start, foreground return, offline fallback and background-task best-effort behaviour.
- Visual preview of the actual existing app UI before any build commit.
- Separate approval before product-code commits, production writes, build or deployment.

## 7. Explicit non-actions during this review

- No product code or app UI changed.
- No database schema or data changed.
- No database names, connection targets, secrets or service settings changed.
- No GitHub Actions schedule was edited or triggered.
- No new retailer hours were imported.
- No build, deployment or publication was run.

## 8. Reference documentation

- Expo BackgroundTask: https://docs.expo.dev/versions/latest/sdk/background-task/
  - Background execution is deferred and inexact; minimum intervals are not exact run times.
- GitHub Actions workflow syntax: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
  - Supports IANA timezone-aware scheduled workflows; scheduled workflows run from the default branch.
- Official Technopolis store locator: https://www.technopolis.bg/stores
  - Publishes individual branch addresses and weekly hours.


### Additional official-source feasibility checks (2026-12-16)

Further read-only web checks found these examples of official chain pages publishing branch-level hours:

- **Kaufland, Veliko Tarnovo:** the official branch page lists ul. Krakow 2B and Monday–Saturday 07:00–21:30, Sunday 08:00–21:30. https://www.kaufland.bg/moyat-kaufland/uslugi/filiali/veliko-trnovo-8600.html
- **Lidl, Veliko Tarnovo:** the official store locator lists two branches; the individual Seres 3 branch page publishes its weekly schedule. https://www.lidl.bg/s/bg-BG/magazini/veliko-tarnovo/ul-seres-3/
- **ЗОРА:** the official store page publishes addresses and branch-specific weekly hours, including its Veliko Tarnovo branch at ul. Magistralna 40. https://zora.bg/page/magazini-zora?grad=veliko-tarnovo
- **Ardes, Veliko Tarnovo:** the official branch page publishes weekday, Saturday and Sunday hours and special-date exceptions. https://ardes.bg/magazini/veliko-tarnovo
- **BILLA:** its official homepage publishes holiday opening-hour notices, but this check did not establish a branch-level ordinary weekly-hours endpoint. https://www.billa.bg/
- **Technomarket:** its official current-information page publishes special-date hours by branch; a complete ordinary weekly-hours source was not established in this check. https://www.technomarket.bg/actualno-magazini

These examples strengthen the feasibility of branch-level collection but do not establish full coverage for all 31 active retailers. In particular, a chain homepage or holiday notice is not a substitute for each branch's ordinary schedule. The monthly source inventory must classify each retailer as: official branch schedule available, official special-hours only, no official hours located, or source unavailable/ambiguous.


## 9. P3-B implementation assessment (read-only follow-up, 2026-12-16)

### Existing behaviour confirmed in source

The current branch already implements most of the intended app-open/foreground behaviour:

- A cold start loads the selected category through `useCatalog`.
- React Native `AppState` transitions from background/inactive to `active` increment `resumeRevision`, causing the selected category load effect to run again.
- `catalogResource` snapshots persist `savedAt` and optionally `checkedAt`; these timestamps already act as per-resource last-successful-fetch markers.
- Local stores and branch-price resources normally revalidate after the ten-minute `freshFor` window.
- Product catalogue snapshots are reused for up to six hours.
- Grocery and technology online-offer resources use `publishedPriceWindow`, with morning and evening boundaries at 06:00 and 18:00 Europe/Sofia. Their successful snapshot timestamp is used to decide whether the current publication window has already been fetched.
- Concurrent reads are coalesced by resource key and locality. A failed refresh retains eligible cached data.

### Gap identified

The approved daily target is 07:00 Europe/Sofia, but the current morning online-offer cache window begins at 06:00 and a separate evening window begins at 18:00. The corrected requirement is one daily refresh boundary only: 07:00. The 18:00 boundary must be removed, not preserved.

### Narrow P3-B code change proposed

1. Replace the two-window `publishedPriceWindow` with a single daily boundary at 07:00 Europe/Sofia. All times before 07:00 belong to the previous local day's 07:00 window; all times from 07:00 onward belong to the current local day's window. Remove the 18:00 window entirely.
2. Update the explanatory comment to describe the single daily 07:00 boundary.
3. Extend `mobile/scripts/test-catalog-sync.cjs` with assertions immediately before and at 07:00 Europe/Sofia in both winter and summer dates, and assertions that times before and after 18:00 remain in the same daily window (no 18:00 refresh).
4. Do not add a second, redundant last-successful-refresh store: `savedAt`/`checkedAt` already provide that state per resource and locality-scoped snapshot.
5. Do not force all categories on every app resume. Existing freshness thresholds, cache fallbacks and request coalescing remain in place.

### Expected outcome

- Opening or foregrounding the app before 07:00 does not prematurely mark the new daily morning publication window as fetched.
- The first eligible load at or after 07:00 triggers the online-offer revalidation for groceries and technology, if that publication window has not already been successfully fetched.
- No separate 18:00 refresh occurs; the next window begins at 07:00 the following local day.
- The app continues to show cached prices immediately, and a failed refresh does not erase usable cached data.
- The implementation does not add another AsyncStorage key or duplicate refresh state.

### Scope limitation

This narrow P3-B adjustment governs the grocery and technology online-offer window. It does not create the server-side 07:00 schedule (P3-A), guarantee exact Android background execution, or change fuel's ten-minute resource freshness policy. Those remain separate work items.

### Verification required after implementation

- Run `node scripts/test-catalog-sync.cjs` from `mobile/`.
- Run the full `npm test` suite and `npm run typecheck` from `mobile/`.
- Confirm the 06:59:59 → 07:00:00 boundary in both winter and summer dates in `Europe/Sofia`.
- Confirm 17:59:59 → 18:00:00 does not advance the daily window.
- Confirm 18:00 and 23:59 remain in the same daily window; the next change occurs at 07:00 the following local day.
- Confirm a failed fetch retains the previous eligible offers.
- Inspect the final diff to ensure no unrelated files or behaviours changed.
- No APK build or deployment is part of P3-B.


### Owner correction to P3-B scope (2026-12-16)

The owner explicitly corrected the proposed behaviour: **remove the 18:00 refresh window entirely**. The intended policy is one daily publication-window transition at 07:00 Europe/Sofia, not a 07:00 plus 18:00 twice-daily policy.

Expected behaviour after the approved code change:

- 00:00–06:59 Europe/Sofia maps to the previous local day's daily window.
- 07:00–23:59 Europe/Sofia maps to the current local day's daily window.
- 18:00 has no special meaning and does not trigger a new fetch window.
- Winter and summer timezone offsets are handled through the existing `Intl.DateTimeFormat` Europe/Sofia conversion.
- Existing cache timestamps, request coalescing and stale-cache fallback remain unchanged.

Tests must cover 06:59:59 → 07:00:00 for winter and summer dates, and verify that 17:59:59 → 18:00:00 and 18:00 → 23:59 do not change the window. No product code has been changed as part of this documentation update.


## 10. Branch implementation update — 2026-12-20

The following branch-only files now implement the first working-hours vertical slice:

- `backend/migrations/versions/0012_branch_working_hours.py` adds branch-level source metadata, seven-day weekly schedules and date-specific exceptions. It is additive and cascades only when a branch is deleted; no migration has been applied to a live database.
- `backend/app/models.py` and `backend/app/main.py` expose the schema and `GET /api/v1/working-hours?locality_id=...`. Missing hours are returned as `NOT_PUBLISHED`; schedules older than 45 days are presented as `STALE`. The API returns upcoming exceptions in the Europe/Sofia date window.
- `mobile/src/catalog/WorkingHoursScreen.tsx` replaces the empty placeholder with branch cards, weekly hours, date exceptions, freshness state and official-source links. All screen strings are translated in the four supported app languages.
- `data/working-hours/manual-verified-2026-12-20.json` contains six official weekly schedules (Kaufland, ЗОРА, Ardes, Technopolis, METRO and Technomarket) and holiday exceptions for ЗОРА, METRO and Lidl. Lidl's ordinary weekly schedule remains explicitly unpublished. The preview directory has 32 active branches in Велико Търново; seven branch identities now have a manually verified record (six weekly schedules and one holiday-only record).
- `scripts/import_working_hours.py` matches exact retailer/locality/address identities. It is read-only by default; writes require `--apply` and `WORKING_HOURS_IMPORT_APPROVED=YES`. No import has been applied.
- `backend/tests/test_working_hours.py` covers API serialization, unpublished branches, schema shape and source-batch validation.

Official source pages manually reviewed on 20 December 2026:

- Kaufland Велико Търново: https://www.kaufland.bg/moyat-kaufland/uslugi/filiali/veliko-trnovo-8600.html
- Lidl Велико Търново, ул. Серес 3 (holiday-only information): https://www.lidl.bg/s/bg-BG/magazini/veliko-tarnovo/ul-seres-3/
- ЗОРА Велико Търново: https://zora.bg/page/magazini-zora?grad=veliko-tarnovo
- Ardes Велико Търново: https://ardes.bg/magazini/veliko-tarnovo
- Technopolis Велико Търново: https://www.technopolis.bg/stores
- METRO Велико Търново: https://www.metro.bg/magazini/veliko-tarnovo
- Technomarket Велико Търново: https://www.technomarket.bg/magazini/veliko-tyrnovo

Read-only preview DB identity validation returned exactly one active branch match for each of the seven records. The three working-hours tables are still absent from preview; no migration or import was applied. No site scraping or automated source extraction was used. Source review was manual. The branch directory snapshot is used only to match the manually reviewed official branch identity; it is not treated as an hours source.

**Remaining before app data appears:** mobile browser regression must finish; then obtain explicit approval for the additive preview migration and the seven-record import, and deploy the preview API. Do not merge or touch production as part of this task.

Monthly review is intentionally a manual verification reminder, not an automated collector. This preserves the owner's no-scraping rule.
