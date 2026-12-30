# Спестовник — active project status

**Current checkpoint: 20 December 2026.** The active branch is `p3-a-remediation`;
the application/test source revision is `9380630a652cf3dbb9a77ae60966e3213289ae28`
(subsequent commits are documentation-only). The current app candidate is
`0.6.0-alpha.6`, preview sequence `025`.

**Canonical current handoff and pending-task list:**
[Alpha.6 remediation status](ALPHA_006_REMEDIATION_STATUS.md).
It records the current CI results, the receipt browser-test failure, approval gates,
and deferred backlog. The Alpha.6 visual source of truth is
[UI_DESIGN_SPEC.md](UI_DESIGN_SPEC.md).

The historical checkpoints below are retained for audit only. Their older
"current task" and "next action" statements are superseded by the canonical
Alpha.6 remediation status. Append new verified work to
[ACTIVITY_LOG.md](ACTIVITY_LOG.md) and owner decisions to
[PROJECT_COMMUNICATION.md](PROJECT_COMMUNICATION.md).

---

## 12 December 2026 — Preview 023 Experimental

The owner requested hosted verification and a commit. Prepared 0.6.0-alpha.4, versionCode 23 on experiment/three-tab-comparison. Strict TypeScript and npm test passed locally. GitHub rejected the credential with HTTP 401. Next push this branch with authenticated access and run Mobile verification at its tip. Hosted checks and physical device testing are pending.

## 12 December 2026 — Three-tab experiment

ACTIVE. The owner requested inline product comparisons and private guest receipt storage on a separate Preview 022 branch. The local experiment moves the shopping list into the menu. TypeScript and the mobile unit suite passed, including filesystem simulation. Browser and physical Android checks remain pending. Next verify merchant filtering, expansion and guest capture, restart and deletion on Android before packaging.

Updated: 29 November 2026 (Europe/Sofia). Project **ACTIVE**. Canonical continuation checklist: [CODEX_HANDOFF.md](CODEX_HANDOFF.md). Historical changes and decisions: [ACTIVITY_LOG.md](ACTIVITY_LOG.md) and Git history. Resume from this checkpoint without rereading old conversations. The reconstructed and ongoing decisions are in the [project communication record](PROJECT_COMMUNICATION.md).

## Current checkpoint — 29 November 2026

The scheduled renewal passed on the merged retry fix. GitHub verified exact public readback for one grocery and four technology offers and passed both comparison checks. The later live API check found all five and both comparisons still passed. Build 020 remains gated on production rollout of the candidate routes, live feedback verification, and hosted CI on the exact source. [Scheduled run](https://github.com/Per5on/spestoslav/actions/runs/46197289501) · [Verification record](ACTIVITY_LOG.md#29-november-2026--scheduled-renewal-passed)

## 28 November 2026

The latest scheduled publisher wrote one grocery and four technology offers. Its grocery API read timed out. All five offers were subsequently visible with timestamps from the run, and both live comparisons passed. The focused retry fix merged to `main` as `5d31b4e` after both hosted backend checks passed. The next scheduled renewal is due at 22:37 Sofia time, subject to GitHub scheduling. Build 020 still requires a successful scheduled run and exact-source hosted verification. [Renewal investigation](ACTIVITY_LOG.md#28-november-2026--scheduled-renewal-readback-timeout)

The signed alpha2M build 019 passed at `c86efb4`. The follow-up is in the local working tree on `fix/alpha2m-fuel-grocery-scan` with 164 backend tests and mobile, browser and Android JavaScript checks passing. It adds product-first comparisons, merchant colors, offline startup prices and a barcode reference lookup. Physical Android acceptance and approval of a replacement APK remain pending. [Build 019](https://github.com/Per5on/spestoslav/actions/runs/46054704600) · [Handoff](CODEX_HANDOFF.md)

At 14:19 Sofia time, production served six grocery, eleven technology and seventeen fuel offers. The live comparison check passed for two grocery products in Варна and two technology products across five localities. Fuel coverage is A95, diesel and LPG. Review the candidate publisher rollout and verify the next scheduled renewal through expiry. The combined fuel endpoint, premium grades and broader merchant coverage remain open. [Development log](ACTIVITY_LOG.md#28-november-2026--handoff-reconciliation-and-release-checkpoint)

The owner approved `0.6.0-alpha.1` for build `020`, Android version code `20`. The working tree includes the metadata and the dry native project matched build 019's app ID and signing certificate. Local release tests passed. APK approval is pending production rollout, scheduled renewal and exact-source hosted verification. A physical upgrade check follows signed packaging. [Approved naming](CODEX_HANDOFF.md#approved-naming-for-the-next-apk) · [Build 020 preflight](ACTIVITY_LOG.md#28-november-2026--build-020-preflight)

Feedback passed isolated API and authenticated SMTP checks. Production reported delivery unavailable. Verify the live Brevo configuration and confirm receipt of a controlled message before marking feedback live. [Feedback setup](FEEDBACK_SETUP.md)

The 14:29 Sofia audit matched all 34 current offers against the direct sources and verified both databases, both production comparisons and all seven published image URLs. Production still lacks the combined fuel, thumbnail manifest and barcode reference routes and technology source-category values. Candidate browser and database tests passed. Production catalogue reads were around 1.2 seconds from the audit workspace. [Source, connectivity and UI audit](ACTIVITY_LOG.md#28-november-2026--source-connectivity-and-ui-audit)

The thumbnail pack now covers all 2,000 grocery and technology entries. Verified the 110 current WebP hashes in Neon and the candidate's bundled rendering. The production thumbnail manifest rollout remains open. [Thumbnail record](ACTIVITY_LOG.md#28-november-2026--catalogue-thumbnail-pack)

## 27 November 2026 checkpoint

The production publisher is active on `main` every four hours after PR 28 merged. The first live run refreshed six offers and the public API served four grocery and six technology offers in total. Two-retailer comparisons passed for groceries in Варна and technology across three localities. T MARKET and Ardes still depend on earlier valid offers when the hosted fetch misses. Keep direct retailer sources primary and third-party sources on standby. [Production PR](https://github.com/Per5on/spestoslav/pull/28) · [First live refresh](https://github.com/Per5on/spestoslav/actions/runs/45964615435)

The owner approved the `alpha2M` source checkpoint, Android candidate 019 and app 0.5.12, with packaging conditional on exact-commit verification and a successful scheduled price renewal. Both gates passed and build 019 was signed. The physical follow-up compares scanner and startup timings against build 017 on the same ARM device. [Backend rollout](https://github.com/Per5on/spestoslav/pull/29) · [Hosted mobile verification](https://github.com/Per5on/spestoslav/actions/runs/46027322812) · [Scheduled renewal](https://github.com/Per5on/spestoslav/actions/runs/46049263266)

The „Моят магазин“ fallback in signed build 019 uses the labelled brochure maximum when a local selling price is missing. The first exact match was €1.69 for 250 g Deutsche Markenbutter through 6 December.

## Preview 10.9.1 bug-fix release

The priority work is recorded in the [release plan](PREVIEW_006_BACKLOG.md#preview-1091-bug-fix-release-plan). The mobile verification workflow owns type, dependency, browser and asset checks. Removed 17 unused mobile WebPs after confirming they were absent from build 016. The candidate corrects icon assignments and combines the fuel reads. Signed ARM build 017 is available for installation. Hosted verification passed for source `2726bce`. Deploy the backend routes separately before measuring the updated fuel path on-device. [APK artifact](https://github.com/Per5on/spestoslav/actions/runs/45425062806/artifacts/14936930787) · [Android build](https://github.com/Per5on/spestoslav/actions/runs/45425062806) · [Mobile checks](https://github.com/Per5on/spestoslav/actions/runs/45425040496) · [Backend checks](https://github.com/Per5on/spestoslav/actions/runs/45425040439)

## Next preview preparation

The browser mock verified „Обнови цени“, virtualized catalogue and basket rows, cart addition from search, session recovery, and a receipt capture prototype with fiscal QR metadata. Android document capture, long-receipt OCR and physical-device checks remain open. Preview 10.9.1 is now packaged. [Mock results](NEXT_PREVIEW_MOCK.md) · [Next preview tasks](PREVIEW_006_BACKLOG.md#next-preview-preparation)

Cold „Горива“ missed the under-200 ms goal. With an empty price cache and 300 ms added per fuel request, the browser took a median 359 ms from tab selection to the first usable price and 847 ms from navigation. The cached offline revisit took 19 ms after selecting the tab. The candidate now shows a loading indicator while the requests settle. Candidate timings distinguish startup from first-price latency. [Candidate timing details](NEXT_PREVIEW_MOCK.md#preview-1091-fuel-and-thumbnail-checks)

The search follow-up removes the old buttons and checkboxes. Tapping a suggestion adds the product locally, and Enter opens the full results list. Browser median response times changed by 1.3 ms or less in the same warmed fixture. Android keyboard verification remains open. [Search mock](NEXT_PREVIEW_MOCK.md#product-search-follow-up)

Thumbnail reconciliation is open in both „Храни“ and „Техника“. The audit traced mismatches to broad group artwork and incomplete type rules. The live manifest returned 404. The candidate uses specific artwork where matched and a neutral image elsewhere. The app and server validate the WebP digests. Live delivery and installed package size remain open. [Thumbnail plan](PREVIEW_006_BACKLOG.md#thumbnail-reconciliation)

## Current work — preview 10.8.1

At the build 016 checkpoint, the reviewed nationwide directory had 1,585 active branches across its three categories. At the verification snapshot, eligible prices were returned for fuel in 241 localities, technology in 10 and groceries in two. Пловдив has 41 fuel, 45 grocery and 12 technology branches. It had 17 indicative fuel offers and five indicative technology offers in that snapshot. See the current checkpoint above for the nationwide retailer-price rule.

Candidate 016, display label 10.8.1 and app version 0.5.9, explains empty local price coverage in the grocery and technology footer. The staged grocery publisher includes the four reviewed Велико Търново branches. Browser checks used the live API and showed the Пловдив grocery notice, five technology offers and six A95 prices. The candidate also restores the saved theme before the first app screen. The delayed browser preference test passed. The signed ARM package is available for device verification. [APK artifact](https://github.com/Per5on/spestoslav/actions/runs/45352059558/artifacts/14901017390) · [Android checks](https://github.com/Per5on/spestoslav/actions/runs/45352059558) · [Backend checks](https://github.com/Per5on/spestoslav/actions/runs/45352011056) The next steps are recorded in the [release TODO](PREVIEW_006_BACKLOG.md#build-016-release-plan) and [unreleased changelog](../CHANGELOG.md#preview-1081--build-016--app-059). [Preview](references/preview016-plovdiv-grocery.png) · [Rollout evidence](ACTIVITY_LOG.md#23-november-2026--nationwide-rollout-and-build-016)

The candidate now saves catalogue results by selected town, including fuel products, branches and valid prices. It prepares the other tabs after the current tab loads and schedules connected Android background updates with a one-hour minimum interval. Pull-to-refresh uses the same data loading in all three categories. A delayed browser check confirmed that saved fuel prices appear before the network reply, fresh results replace them and a locality change hides the previous town's prices. The next check is actual Android job execution and refresh behavior on the installed package. [Catalogue sync checks](ACTIVITY_LOG.md#23-november-2026--catalogue-loading-and-android-background-sync)

The thumbnail candidate ships 33 consistent WebPs for „Храни“ and „Техника“. A versioned manifest and additive database seed use the same artwork as the bundled offline fallback. The owner approved the preview. Live API rollout and installed-app verification remain pending. The owner also requested inspection of multiple price sources. The current publisher takes one feed per category, and the TODO records the verification rules and candidate source pairs. [Approved preview](references/preview016-thumbnail-reconciliation.jpg) · [Release tasks](PREVIEW_006_BACKLOG.md#thumbnail-reconciliation)

The 23 November nationwide price audit checked 1,585 active branches across 253 localities. Three official grocery archives exposed repeatable branch candidates in 74 of 108 grocery localities. The audit also found that the sealed Burlex archive import stored BGN amounts as EUR in history. The historical repair and rules for combining sources are tracked separately from live coverage and the upcoming APK. [Audit and findings](ACTIVITY_LOG.md#23-november-2026--nationwide-price-source-audit-and-regression-check)

Preview 10.8.1 corrects the sealed archive's currency normalization, retains separate source observations, and restores the receipt review selectors. The isolated currency repair and replay passed. Apply the production repair and backend rollout separately. The latest live readiness check served 17 indicative fuel offers and zero current grocery or technology prices. Fresh source observations passed the read-only collection checks. [Checks and next steps](ACTIVITY_LOG.md#24-november-2026--preview-1081-currency-and-regression-checks)

The owner deferred the GitHub repository rename to `Per5on/spestovnik`. The receipt-worker compatibility patch remains in draft. [Compatibility PR](https://github.com/Per5on/spestoslav/pull/25)

The future subscription proposal documents a free comparison tier and a possible paid alerts tier. Current remediation targets historical defects. Receipt commit-response recovery is implemented in the candidate and verified locally. Backend rollout remains pending. [Subscription plan](SUBSCRIPTION_PLAN.md) · [Remediation TODO](PREVIEW_006_BACKLOG.md#historical-defect-remediation)

## Bug-fix build 015

Prices now appear in live verified Varna technology and fuel and Veliko Tarnovo fuel after the reviewed directory additions and the KARAI refresh. Sofia grocery availability remains a pilot. The four-hour publisher and account/search safeguards are staged. The signed ARM APK and both hosted PostgreSQL jobs passed for source `430abff`. The owner confirmed installation and reported that the camera appears to work. [APK artifact](https://github.com/Per5on/spestoslav/actions/runs/45210084849/artifacts/14836831458) · [Android checks](https://github.com/Per5on/spestoslav/actions/runs/45210084849) · [Backend checks](https://github.com/Per5on/spestoslav/actions/runs/45210224790) [Build notes](BUG_FIX_015.md) · [Browser evidence](references/bug-fix-015-varna.png)

**Велико Търново device report.** The city had no current grocery or technology prices when the owner tested. After a focused Burlex publication, the deployed API returned 2,713 current prices for 835 products across four branches. Build 015 rendered those prices in a live browser check. The owner then confirmed that refreshing on their phone loaded grocery prices. The browser check also showed six indicative A95 prices. Technology coverage and recurring grocery publication are open. The first new grocery observations expire at about 08:26 on 24 November, Sofia time. [Activity log](ACTIVITY_LOG.md)

**Nationwide directory validation.** The isolated database accepted all 1,563 reviewed seed records in 16 batches. A complete replay preserved every stored branch. The result includes 41 fuel, 45 grocery and 12 technology branches in Пловдив. The test snapshot supported indicative fuel prices in 241 localities and technology prices in 10. Grocery price coverage was still two localities. See the current build notes above for the follow-up rollout. [Validation evidence](ACTIVITY_LOG.md#23-november-2026--nationwide-directory-validation)

## Beta_10.8

The owner requested the Beta_10.8 build and a changelog covering all versions. It uses sequence 014 and app version 0.5.7. The shared API database now contains six official locality mappings, four corroborated GTINs and 1,358 historical grocery observations. The isolated import replay preserved IDs and current prices. The refreshed candidate adds „За приложението → Трети страни“ and puts attribution links there. [Changelog](../CHANGELOG.md) · [Browser preview](references/beta-10.8-third-parties.png)

**Beta_10.8 APK ready for device testing.** The signed ARM test APK for source `cb8d736` passed Android CI for `arm64-v8a` and `armeabi-v7a`. Both hosted PostgreSQL jobs passed. Physical installation and camera scanning are pending. [APK artifact](https://github.com/Per5on/spestoslav/actions/runs/45191123258/artifacts/14826956549) · [Android run](https://github.com/Per5on/spestoslav/actions/runs/45191123258) · [Backend checks](https://github.com/Per5on/spestoslav/actions/runs/45191136452) Live password recovery still needs the beta backend deployed. Feedback delivery still needs its production mail setup and a live test.

The owner requested an applicability review of `check_and_verify.docx`. It confirmed that the daily workflow monitors sources without publishing prices and that the candidate recovery endpoints rely on provider-side limits. Recorded the release priorities, corrections and existing backlog in the [activity log](ACTIVITY_LOG.md#23-november-2026--beta_108-document-review).

### Preview 010.7 and beta preparation

Backend cleanup is prepared in the working tree. It consolidates catalogue and receipt review helpers, tidies imports, and adds a pinned Ruff check to backend CI. Local checks passed. [Activity log](ACTIVITY_LOG.md).

The next backend commit tasks include a read-only expiry fix and a dry-run-first receipt orphan sweep. The expiry variant passed a focused SQLite check in isolation. The sweep is queued for adaptation and disposable-storage verification. [Commit tasks](PREVIEW_006_BACKLOG.md#23-november-2026--next-commit-and-beta-checklist).

The owner added the header, catalogue, fuel, locality, and live price requirements for the next beta. Visual review comes before including the changes in the build or APK commit. APK packaging requires explicit approval after code review, backend verification and dry tests. [Next commit and beta checklist](PREVIEW_006_BACKLOG.md#23-november-2026--next-commit-and-beta-checklist).

The live Sofia catalogue now has 34 technology branches, 113 petrol stations, 875 regular grocery branch prices and seven source-backed WebP links across the two product catalogues. A backend-only fix that restricts nationally published prices to retailers with active stores in the selected locality and restores the merchant directory passed CI and merged. Render is live on the exact merge. A real two-item Techmart basket returned €303.99 in Sofia and no Techmart quote in Мадан. The live API also returns 17 indicative chain fuel prices across six retailers. Scheduled refresh, wider price and image coverage, and beta APK approval remain pending. [Backend PR 22](https://github.com/Per5on/spestoslav/pull/22) · [Comparison](references/beta-live-sofia-comparison.png) · [Fuel](references/beta-live-sofia-fuel.png).

The fuel candidate groups shared chain estimates into one row with the local branch count. Confirmed station prices that differ appear below the estimate with their address. Live Sofia data and an injected exception passed the browser checks. The isolated browser workflow also passed camera and barcode fallback, sign-in, receipt upload, Bulgarian OCR, review and deletion. Live sign-in and receipt acceptance require an authorized test account. Live feedback remains unavailable. [Grouped fuel preview](references/beta-live-sofia-fuel-grouped.png).

The price-source workflow is now on the default branch with daily checks for „Храни“, „Техника“ and „Горива“. The first hosted run passed for all three categories and generated reports. Live publication and validated fallback matching remain open. „Забравена парола“ is implemented in the app and backend candidate with a passing local browser workflow. Live code delivery is unverified. The owner will report the physical-device check. [Beta checklist](PREVIEW_006_BACKLOG.md#backend-and-beta-acceptance) · [Recovery preview](references/beta-forgot-password-code.png).

A data and performance audit verified public sourcing candidates, measured the 15 MB database, and identified cross-category price overfetch. Candidate changes narrow the price feed, decouple confirmed and indicative responses, and index product search. Local browser and code checks passed. The reviewed locality and barcode pilot is recorded above. On-device responsiveness remains pending. [Audit](CODEX_HANDOFF.md#public-data-and-responsiveness-audit).

The candidate implements the approved itemized comparison, both group pop-ups, palette removals, and the licensed thumbnail pilot. Pre-build checks passed. The owner approved internal ARM packaging after the 10.6 verification. Live API rollout, physical-device acceptance, and broader product-image coverage remain pending. [Handoff](CODEX_HANDOFF.md) · [Comparison preview](references/preview-10.5-comparison.png)

22 November layout and artwork update passed local checks. x86_64 packaging and hosted emulator verification were removed. The next approved build will package ARM only. Installed smoke requires an ARM device. [Browser preview](references/preview-10.5-compact-layout.jpg).

22 November follow-up. Category icons are 20 pt with 10 pt top and bottom padding. The saved merchant directory includes 174 technology locations from seven retailers and the earlier grocery update. Next release steps are ARM packaging, API rollout and data import, then physical-device acceptance. [Source counts and decisions](CODEX_HANDOFF.md).

The saved directory now also includes 724 stations from the six requested fuel chains. The source counts and locality exclusions are in the [handoff](CODEX_HANDOFF.md).

The owner approved the left fuel toolbar preview. Обнови is anchored at the right edge and Дизел moves up when it fits. [Browser preview](references/alpha-preview10.6-fuel-toolbar.png).

The market-scale logo is configured for the launcher and in-app header. [Visual preview](references/scale-logo-app-preview.png).

The owner confirmed the existing 10.6 APK installs. The follow-up candidate combines 8 pt tab padding, the approved responsive fuel toolbar, and the market-scale launcher and header logo. The location field is slightly narrower and highlighted. The Preview 010.7 ARM build passed. Physical-device installation is pending. [Android run](https://github.com/Per5on/spestoslav/actions/runs/45062475962). [Candidate preview](references/candidate-location-preview.png).

## Verified baseline — Pre-alpha 010

**Internal 010 build successful. Live testing pending.** [Run 44923545071](https://github.com/Per5on/spestoslav/actions/runs/44923545071) at `2d19a0c984215cd052e6e7ad341c5aa938605592` passed Android 10 emulator smoke, ARM phone APK verification, and test-signed AAB validation. App version 0.5.3 and Android version code 10. Physical-device and live API/data acceptance remain open. Next work is product-matched Food/Technology WebPs and itemized merchant basket comparison. See the [handoff and proposed layout](CODEX_HANDOFF.md) and [TODO](PREVIEW_006_BACKLOG.md).

## Baseline — Pre-alpha 009

Added «Изтрий данни» with offline guest reset and authenticated cloud erasure. The owner authorized the internal APKs and AAB. The source, backend and browser checks passed, and the Android workflow runs the installed emulator APK before packaging the ARM APK and test-signed AAB. The daily summary and live-data limits are in the handoff.

Added and verified the «Облик» preferences locally. The dedicated Neon thumbnail database is seeded and checked, and the API-to-database path passed in the local dry test. Render linkage and the live Brevo inbox test remain pending.

Local branch `codex/pre-alpha-009` is based on verified Preview008. The candidate shows bundled sample photos by default with a persistent off switch. The feedback form reached a local authenticated TLS SMTP receiver through the actual API. Live inbox delivery awaits a verified Brevo sender and Render secret. Local evidence and the next device checks are in the handoff.

## Preview008 and follow-up

Locality search ordering is ready for backend review and deployment. Prefix matches appear first, with alphabetical ordering within both result groups. The app currently has no associated website or web deletion link.

Preview008 passed Android 10 smoke and ARM packaging on run 44309388382. The verified internal APK is 43,321,725 bytes, 42.7% smaller than Preview007. Production AAB signing, real account/receipt acceptance, and physical ARM checks remain open.

Local, uncommitted changes are in `/workspace/work/spestoslav` on `codex/preview-008`, based on `daa73ae`. Reviewed [draft PR #19](https://github.com/Per5on/spestoslav/pull/19) and the open menu, toolbar and inventory issues. The backend matrix passed on the committed head. Android jobs were skipped by the workflow condition.

The backend changes cover locality ranking, account and receipt deletion, and registration errors. The app changes cover shared location search, controls, Settings, About, session recovery and receipt state. Local backend, mobile, and simulated browser evidence is recorded in the handoff and activity log. Native acceptance and a real managed-account deletion remain open. No commit or deployment was made during the recheck.

Optimization changes and browser dry results are recorded in the canonical handoff. Android prebuilds are configured. The original visual requests and the ABI-separated workflow were rechecked before the internal Preview008 candidate commit. Android 10 CI and physical ARM testing are separate gates.

## Previous Preview007 authorization

Recheck for missed errors and build Preview007 **without an email provider**. Build permission is granted. Email delivery stays disabled; do not ask for keys now. Preserve Preview005, previous APKs, reference images, inventory history and recovery branches. This is an internal test APK, not Google Play publication.

## Verified now

- Backend PR17 merged as `9ba223de25942d2c1e862b49a5ca93087f24d9c9`. Render deployment `dep-dbua0l6k1f9s739t83d0` is live. Public OpenAPI reports0.6.0; `/ready` succeeds.
- Backend head557d900:100 PostgreSQL/OCR tests passed; exact-head CI44121768070 passed both SQLAlchemy legs. App head `5a1abb0a76ecc41da4c46c00f49dc3c5e22778e0`: backend CI44149787804 passed; fresh Android run44149787807 passed, including actual image decoding, camera permission/preview and synthetic barcode decode.
- Shared Neon catalogue synchronized and replayed unchanged:1000 groceries,1000 technology products, five fuel types.139 stores / one inactive and zero current prices remain unchanged. Recovery branch retained. The transport audit corrected doubled-percent names before shared import; regressions preserve existing flags/barcodes/brands/aliases.
- Live snapshots return1000 items each; all nine sample images load overHTTPS with image MIME types and attribution. Images are exemplary, unverified and unpriced.
- Sofia location lookup succeeds; all46 grocery branches returned match its canonical locality. Technology/fuel return zero local branches rather than fabricated availability. National directories include all requested chains.
- Feedback availability returnsfalse; valid disabled submission returns503. Unauthenticated account/receipt access and a synthetic invalid sign-in return401. This verifies rejection boundaries, not successful account/private upload acceptance.

## Pending / limits

Updated: 17 November 2026 (Europe/Sofia). Project **ACTIVE**. Canonical continuation checklist: [CODEX_HANDOFF.md](CODEX_HANDOFF.md). Historical changes and decisions: [ACTIVITY_LOG.md](ACTIVITY_LOG.md) and Git history. Resume from this checkpoint without rereading old conversations.

## Current authorized task

Recheck for missed errors and build Preview007 **without an email provider**. Build permission is granted. Email delivery stays disabled; do not ask for keys now. Preserve Preview005, previous APKs, reference images, inventory history and recovery branches. This is an internal test APK, not Google Play publication.

## Verified now

- Backend PR17 merged as `9ba223de25942d2c1e862b49a5ca93087f24d9c9`. Render deployment `dep-dbua0l6k1f9s739t83d0` is live. Public OpenAPI reports0.6.0; `/ready` succeeds.
- Backend head557d900:100 PostgreSQL/OCR tests passed; exact-head CI44121768070 passed both SQLAlchemy legs. App head `5a1abb0a76ecc41da4c46c00f49dc3c5e22778e0`: backend CI44149787804 passed; fresh Android run44149787807 passed, including actual image decoding, camera permission/preview and synthetic barcode decode.
- Shared Neon catalogue synchronized and replayed unchanged:1000 groceries,1000 technology products, five fuel types.139 stores / one inactive and zero current prices remain unchanged. Recovery branch retained. The transport audit corrected doubled-percent names before shared import; regressions preserve existing flags/barcodes/brands/aliases.
- Live snapshots return1000 items each; all nine sample images load overHTTPS with image MIME types and attribution. Images are exemplary, unverified and unpriced.
- Sofia location lookup succeeds; all46 grocery branches returned match its canonical locality. Technology/fuel return zero local branches rather than fabricated availability. National directories include all requested chains.
- Feedback availability returnsfalse; valid disabled submission returns503. Unauthenticated account/receipt access and a synthetic invalid sign-in return401. This verifies rejection boundaries, not successful account/private upload acceptance.

## Pending / limits

- Fresh APK downloaded/checksummed and screenshot inspected. Artifact14360295033;75567529bytes; SHA25636cf2c5bb17d9021bc0bf7edd0989907f9017218fc6ea9b646b235a50e9312ba. Previous APKs preserved. See handoff download link.
- No verified current prices, station-level Fuelo API access or verified GTIN coverage; catalogue identities are not live offers.
- Real authenticated receipt upload/storage/OCR and physical-device acceptance need legitimate fixtures/account access. Mocks/local tests do not prove them live.
- Email intentionally deferred until private Brevo setup and delivery test. No paid upgrade authorized.
- PR15 inventory reconciliation remains separate: exact-head CI passed; proposed five-store import unapplied.
- Optimization/header/ABI/R8 trial, three complete final-source passes, remaining privacy/operator publication details and Google Play preparation remain open. No speculative deletion/purge or bulk source replacement.
- Review patch of 18 November (account deletion route, auth/receipt UX fixes, tests) is unmerged. The Preview008 branch passed backend CI and the local follow-up passed direct PostgreSQL checks; see [ACCOUNT_DELETION.md](ACCOUNT_DELETION.md). It requires a new preview sequence for any APK.

### 2026-12-12 — Preview 023 price recovery

Local work on `fix/preview-023-price-recovery`. HTTPS API reachable through workspace proxy. Neon preview/bgprices read-only counts were 5,224 locality links and 17,862 observations through Dec 9, including 343 in Велико Търново. Public category endpoint returned 404. PR #44 remains draft. Dec 11 dry run produced 75 categories and 17,846 prices.
Mobile tests and strict unused checks passed for HTTPS enforcement, manual refresh and cache retention changes. Draft daily job at proposed 06:00 Sofia passed YAML, shell syntax and sample public response checks only. Requires loader on main and CATEGORY_PRICE_DATABASE_URL. Pending owner approval for rollout, hosted tests, public readback and Android verification. No production writes or APK build.

### 2026-12-12 — Live API and yoghurt verification

PR #44 deployed on Render (8891451). Neon preview / bgprices, Велико Търново 10447, 343 public rows matched database category, retailer, both prices and date by checksum. Replayed 3.6% 400 g yoghurt with live snapshots. Escaped percent signs caused zero vendors. Local normalization restored five category references. Mobile tests and TypeScript passed. Device refresh error still unconfirmed. No new APK.

### 2026-12-12 — Technology comparison recovery

Local only. Restored follow-up snapshot after checking 942 IDs, model names and source codes against the API. National technology offers labelled Online independently of local stores. Live replay of 1,000 products returned 8 with current prices, 934 with dated references only and 58 without prices. Mobile tests, TypeScript and diff checks passed. Basket totals assessed only. No APK or deployment.

### 2026-12-12 — Shopping list comparison

Local fix/preview-023-price-recovery adds Сравни цените to the nonempty list footer. Separate grocery and national technology totals share catalogue offers. Partial quotes show subtotals and missing lines. Dated references, grouped groceries and capped offers are estimates. Current complete totals rank ahead of estimates. Mobile tests, strict unused TypeScript checks and diff checks passed. Mocked React rendering with API snapshots exercised open/close, two yoghurts (five estimates) and three technology units (€53.97). Native Android pending. No push, build or deployment.

### 2026-12-12 — ACTIVE · Preview 023 follow-up held locally

Owner requested pre-publication logging and checks. See ACTIVITY_LOG.md for evidence and outstanding integrations. Extended browser workflow passed with the new password label, basket expansion, €5.50 changing to €6.75 on quantity increase, separate €1.00 partial subtotal, missing product and exclusion of out-of-town merchants. Scanner retained based on four confirmed product mappings. Logo, loader mapping and CI consolidation are local. Next engineering work is store reconciliation, backend recovery, fuel and technology renewal, feedback configuration checks, and private signing preparation. Owner approval remains separate for publication and packaging. No new build or production writes.

### 2026-12-12 — ACTIVE · Single-source pricing reassessment

Owner accepts attributable prices from one source including Fuelo and brochures. Keep product identity, location, units, validity, promotions and source dates. Live Sofia returned 9 mini_mart stores and 0 category offers. Scheduled Techmart scope on main is 9 SKUs. Live technology response was 9 offers across 8 products. Fuelo’s 12 December public table covered 29 of 30 chain-grade pairs for six supported chains, missing OMV LPG. Live Велико Търново fuel snapshot still had 0 offers. Scheduled run 48939596961 failed fuel and comparison steps. Feedback disabled and recovery routes missing in production. Isolated auth, Fuelo and loader tests passed 24, skipped one database test. No production changes.
Next local work is email-code recovery integration, Mini Mart address reconciliation, wider technology renewal and Fuelo ingestion with last-known-price retention. Verify feedback delivery and signing migration separately. Require approved rollout and scheduled readback before requesting APK approval.

### 2026-12-12 · Local candidate 024 / 0.6.0-alpha.5

Unpublished work on fix/preview-023-price-recovery. Account recovery uses the signed-in email. Feedback retries preserve drafts. Shopping-list comparison includes quantities and missing items. Mini Mart adds 364 entries beyond nine Sofia records, pending directory rollout. Keep Костенец 38902 separate from 38916. Dated technology coverage is 946/1000. Fuelo sampled all five grades. Scheduled workflows have not been activated here.

Private signing requires the alpha-signing environment with ALPHA_KEYSTORE_BASE64, ALPHA_STORE_PASSWORD, ALPHA_KEY_PASSWORD and ALPHA_KEY_ALIAS secrets and the independently checked ALPHA_CERT_SHA256 variable. The owner retains a secure key backup. Install bg.spestoslav.alpha alongside 023. Keep 023 installed with its data intact. Receipts do not migrate automatically. Verify signed installation, offline restart, upgrade and receipt retention on Android before distribution.

### 2026-12-12 · Owner decision for Preview 024 and later

The owner accepts prices from kolkostruva.bg, retailer listings, broshura.bg and Fuelo as already verified at source. One identified source is sufficient. Drop the earlier requirement for independent confirmation or a second matching quote. This includes indicative Mini Mart and technology offers. Use Fuelo first for fuel and KARAI as a fallback. A missing second source never blocks display or renewal.

Keep the source, observation date, applicable location, product model or pack, currency and promotion conditions. Show cached prices with their dates until refreshed. Label chain averages and sample offers as indicative. Continue checking import accuracy and app delivery. Release approvals and source access requirements remain in place.
