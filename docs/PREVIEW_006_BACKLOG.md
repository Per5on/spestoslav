> **Historical backlog:** this document contains Preview 006 and older beta tasks, including stale checklists. It is not the current active task list. Use [ALPHA_006_REMEDIATION_STATUS.md](ALPHA_006_REMEDIATION_STATUS.md) for current priorities and [UI_DESIGN_SPEC.md](UI_DESIGN_SPEC.md) for the approved Alpha.6 visual direction. Revalidate any old item before reopening it.

## Preview 10.9.1 bug-fix release plan

Use the signed preview 10.8.1 (build 016) as the comparison baseline. The approved APK uses build 017 and app version 0.5.10. This plan covers the 24 November changes and carries over the unresolved defects that affect them.

| Order | Work | Automated verification and benefit |
| --- | --- | --- |
| 1 | **Run verification before committing.** Check internal imports, assets, manifests, package declarations and runtime URL consumers. Remove proven dead paths. Review each change against the behavior it fixes. | Strict TypeScript, mobile tests, Expo dependency validation, Android JS export, backend lint and tests against disposable PostgreSQL, and six local browser suites. Save before-and-after evidence for the affected behavior, size, request count or timing. |
| 2 | **Correct icons in „Храни“ and „Техника“.** Replace mismatches, resolve missing assignments, unify content hashes and eliminate redundant delivery paths. | Exercise the whole fixture catalogue with the actual resolver, compare SHA-256 and byte counts, and test known wrong pairings, remote failure, cached upgrades and offline display. Compare live manifest coverage separately. [Thumbnail reconciliation](#thumbnail-reconciliation) |
| 3 | **Fix cold loading in „Горива“.** Separate loading from the empty state and shorten the path to the first eligible local price. Retain locality isolation and validate pull-to-refresh and background sync in all three tabs. | Repeat identical cold, delayed, warm and offline fixtures. Record time from launch and from selecting the tab against the under-200 ms target. The mock baseline at 300 ms injected delay was 847 ms from navigation and 359 ms from tab selection. Recheck on automated Android runs where an ARM test target is available. [Mock timing](NEXT_PREVIEW_MOCK.md#fuel-cold-start) |
| 4 | **Carry forward simplified product search and comparison.** Keep „Обнови цени“, tap-to-add in both product tabs, Enter for all matches, and the virtualized 15-row initial batch. | Check old controls are absent, duplicate additions increment once, clearing the input restores the catalogue, all matches are reachable, and itemized comparisons and totals still work. Compare warm interaction timings and mounted row counts. [Search evidence](NEXT_PREVIEW_MOCK.md#product-search-follow-up) |
| 5 | **Close session and receipt regressions.** Keep safe read recovery after a rejected access token. Check offline recovery, confirmed expiry, password reset and receipt access. Verify barcode and receipt fallback. Assess native document capture and long receipts against the browser mock before claiming support. | Use simulated renewal, expiry and recovery, stale-token and no-write-replay checks. Exercise barcode, private receipt storage, Bulgarian OCR and fiscal QR. Keep native cropping, multipage OCR and provider email behavior open until verified end to end. |
| 6 | **Check data integrity and existing backend remediation.** Recheck nationwide coverage, correct EUR amounts and expiry, source reconciliation, and the receipt orphan report in isolated storage. | Use the existing daily source checks and compare catalogue/price coverage by locality. Keep production writes and irreversible sweeps separately authorized. [Price checks](#multi-source-price-verification) · [Backend backlog](#historical-defect-remediation) |
| 7 | **Record the release result.** Compile and verify the exact candidate once APK packaging is approved. Run the available automated Android smoke checks and retain the signed ARM artifact, hashes, size delta and results with the source commit. | Mark only verified items complete. Report failures and checks that lack a test target with the evidence. [Android workflow](../.github/workflows/android-preview.yml) |

The local browser entry point is `python mobile/scripts/verify-browser.py`. It prepares disposable fixtures, compiles the web simulation, runs its browser suites and stops its servers. The GitHub workflow runs the same command and saves evidence. Keep the existing backend database matrix. Only signed APK packaging retains the earlier approval gate. [Mobile workflow](../.github/workflows/mobile-tests.yml)

## Next preview preparation

- [x] **Label price refresh.** Use „Обнови цени“ in „Храни“ and „Техника“, with translations for all six languages. Keep the receipt and directory refresh labels specific to their actions. Fuel retains pull-to-refresh. Browser checks passed at standard and narrow widths. [Browser preview](references/next-preview-refresh-prices.png)
- [x] **Virtualize the three catalogue lists and basket.** Start at 15 rows. Search suggestions also start at 15. In the Chromium fixture, 10.8.1 mounted 40 initial grocery cards and 80 after Show More. The candidate mounted 15 initially and 32 after scrolling past the first batch. Cached data and payload sizes are unchanged.
- [x] **Compare 10, 15 and 20 in the browser mock.** The fuel timings at the same 100 ms simulated delay did not show a useful advantage for changing the 15-row default. Check Android time to first usable row, fast-scroll blank frames, active thumbnail requests and memory before tuning. [Mock results](NEXT_PREVIEW_MOCK.md)
- [x] **Measure fuel cold loading in the mock.** Separate browser navigation to first usable price, tab selection to first usable price and the cached offline revisit. Verify that switching to Пловдив removes the Sofia price.
- [x] **Combine locality-scoped fuel reads and correct the loading state in the candidate.** The browser verifies the single request, loading indicator, older API fallback and locality isolation. [Candidate evidence](NEXT_PREVIEW_MOCK.md#preview-1091-fuel-and-thumbnail-checks)
- [ ] **Profile Android fuel cold start after rollout.** Aim below 200 ms and record cold launch and cold tab selection separately. Time app rendering, locality and grade resolution, station data and the first eligible price independently. Distinguish a pending request from a completed result with no price. Verify Android pull-to-refresh and background sync on the handset. [Timing details](NEXT_PREVIEW_MOCK.md#fuel-cold-start)
- [x] **Simplify product search and direct add.** Remove „Приложи“, „Изчисти“ and filter selection state. Tap a suggestion to add it locally. Enter shows all category matches in the virtualized catalogue. Clearing the input restores the catalogue. Check the Android keyboard Search action before release. [Search mock and timing](NEXT_PREVIEW_MOCK.md#product-search-follow-up)
- [x] **Fix the avoidable sign-in path.** After a protected 401, refresh the provider session and retry a safe read once. A confirmed provider expiry still prompts for sign-in. Writes stay explicit. [Mock results](NEXT_PREVIEW_MOCK.md)
- [ ] **Verify the user's sign-in report on Android.** Check cold start, resume, offline recovery, expiry and refresh. Compare the stored session with provider cookie rotation. The current managed branch exposes no custom hash setting. Documented Better Auth default is scrypt. [Password hashing](https://better-auth.com/docs/reference/security)
- [x] **Mock receipt document capture and fiscal QR.** Preview two images for a long receipt, fall back to one photo, reject an over-limit image, and decode fiscal metadata locally. The QR supplies fiscal ID, receipt number, date, time and total. [Mock results](NEXT_PREVIEW_MOCK.md)
- [ ] **Validate and implement native receipt capture.** Evaluate Google ML Kit automatic crop on supported Android devices with the existing camera as fallback. Measure first-use download, scanner launch time, segmentation, OCR accuracy and upload size on real short and long receipts. The existing endpoint accepts one JPEG, PNG or WebP up to 8 MiB and 20 megapixels. Keep fiscal QR separate from product GTIN and use OCR or supported digital receipts for line items and currency. [Android document scanner](https://developers.google.com/ml-kit/vision/doc-scanner/android) · [NRA technical specification](https://nra.bg/wps/wcm/connect/nra.bg25863/6e2bcfb7-8035-445d-901f-e7f49a3d772e/Naredba%2B%E2%84%96%2BN-18%2B%2B2006.pdf?CACHEID=ROOTWORKSPACE.Z18_PPGAHG8009LJC0QTR5C2HH30I6-6e2bcfb7-8035-445d-901f-e7f49a3d772e-psWyuRZ&MOD=AJPERES)
- [x] **Package the approved preview 10.9.1 APK.** Verified both ARM ABIs, signing continuity and the downloaded SHA-256 for build 017. [APK artifact](https://github.com/Per5on/spestoslav/actions/runs/45425062806/artifacts/14936930787) · [Android build](https://github.com/Per5on/spestoslav/actions/runs/45425062806) · [Mobile checks](https://github.com/Per5on/spestoslav/actions/runs/45425040496) · [Backend checks](https://github.com/Per5on/spestoslav/actions/runs/45425040439)

## Build 016 release plan

Build 016 is the next Android candidate, with display label 10.8.1 and app version 0.5.9. [Future release changelog](../CHANGELOG.md#preview-1081--build-016--app-059)

- [x] **Roll out the reviewed directory.** Published 1,585 active branches. Live checks in Пловдив found five indicative technology offers and 17 indicative fuel offers. The candidate shows when the selected town has no current grocery or technology prices. [Rollout record](ACTIVITY_LOG.md#23-november-2026--nationwide-rollout-and-build-016) · [Preview](references/preview016-plovdiv-grocery.png)
- [x] **Run candidate checks.** Mobile tests, strict TypeScript, Expo configuration, live browser checks, and both hosted PostgreSQL jobs passed for source `dcbdea2`. [Hosted checks](https://github.com/Per5on/spestoslav/actions/runs/45249343835)
- [x] **Speed up loading across the three catalogue tabs.** Save fuel products, local shops and unexpired confirmed and indicative prices by town. Prepare the other tabs after the active tab loads. The delayed browser fixture displayed the saved Sofia A95 price in 140 ms, updated it after refresh and removed it after a town switch. [Evidence](ACTIVITY_LOG.md#23-november-2026--catalogue-loading-and-android-background-sync)
- [x] **Add Android pull-to-refresh and background sync.** „Храни“, „Техника“ and „Горива“ share the refresh logic. The Android job refreshes public data for the saved town with a one-hour minimum interval. Mobile checks and Android JavaScript export passed, as did both hosted PostgreSQL jobs for source `504f36b`. [Hosted checks](https://github.com/Per5on/spestoslav/actions/runs/45254713574)
- [x] **Package the approved Android test APK.** Verified signed ARM build 016, app 0.5.9, Android version code 16 and the downloaded SHA-256 for source `d1a6a2d`. [APK artifact](https://github.com/Per5on/spestoslav/actions/runs/45352059558/artifacts/14901017390) · [Android checks](https://github.com/Per5on/spestoslav/actions/runs/45352059558) · [Backend checks](https://github.com/Per5on/spestoslav/actions/runs/45352011056)
- [ ] **Verify catalogue sync on an ARM phone after packaging.** Check pull-to-refresh separately in „Храни“, „Техника“ and „Горива“. Time the first and repeat fuel loads. Verify that a WorkManager run updates the saved town, that valid prices remain visible on a slow or unavailable connection, and that switching towns and offer expiry remove prices that no longer apply.
- [ ] **Verify on an Android device.** Confirm install or upgrade, retained locality and basket, price refresh and comparison, the empty-price notice, camera barcode lookup and receipts. Cold-launch with a saved custom palette and dark mode to confirm the first app screen uses the saved theme. Use София or Велико Търново for grocery coverage when current prices are available. Check Пловдив for indicative technology and fuel offers and for the grocery empty state while coverage is absent.
- [ ] **Expand and sustain live prices.** Find a fresh, reusable grocery source for Пловдив, then verify retailer, branch, product identity, currency and validity before publication. Extend the same checks to other underserved towns. Activate the staged four-hour publisher for sources cleared for recurring reuse and verify a scheduled run publishes before existing prices expire. Include the reviewed Велико Търново branches when the grocery feed is enabled.
- [ ] **Verify live account and email flows.** Use an authorized inbox to check recovery-code expiry and reuse, old-session revocation, sign-in and reset attempt limits, and receipt access after recovery. Confirm feedback delivery separately. Keep these results distinct from fixture checks.

### Thumbnail reconciliation

- [x] **Audit both catalogues and the current delivery path.** Applied the mobile resolver to 1,000 live products in each tab. In „Храни“, 990 products resolve to broad group art. Of 29 names containing a biscuit term, 27 receive sliced bread, one pantry art and one drinks art. All four beer entries receive the juice bottle. In „Техника“, 189 products lack a matching type rule. Milk frothers inherit a set of small appliances, and a wireless doorbell inherits the smart-speaker image. Some matched types also share misleading art, including tumble dryers using the washing-machine image.
- [x] **Correct the reported artwork mismatches in the candidate.** Dedicated product-type art covers biscuits, beer, milk frothers, doorbells and tumble dryers. The resolver uses a neutral image for uncertain assignments. [Candidate evidence](NEXT_PREVIEW_MOCK.md#preview-1091-fuel-and-thumbnail-checks)
- [ ] **Expand reviewed artwork coverage and confirm rollout.** Inventory both catalogues by stable product ID, verified GTIN or scoped merchant/manufacturer code. Prefer verified and licensed exact product photos. Assign reviewed representative WebPs by specific type, beginning with biscuits, beer, milk frothers, doorbells and tumble dryers. Give unclassified items a neutral placeholder and list them for review. Validate every published row against the pack and review a cross-tab contact sheet, including groceries grouped under the wrong umbrella, tech accessories and duplicate names. Preserve credits and the illustrative-image notice.
- [ ] **Use a single image identity across delivery and caching.** Generate the mapping and SHA-256 manifest from one asset source. Address managed WebPs by a digest of their actual bytes, store each unique payload once, and verify that bundled and served variants agree. Review the seven external exact-image links for permission to mirror or retain them under their current credits. Use a verified digest for managed copies. Confirm public manifest delivery, immutable cache headers, missing files, corrupted bytes and invalidation when art changes. The candidate already hashes its 33 catalogue WebPs, but the deployed manifest returned 404 and the seven live external links carry no SHA-256 version.
- [ ] **Remove redundant links and measure the real size change.** Trace consumers of the old symbol API and database seed, repeated requests for bundled art, and parallel sample and production references. Retire only paths with a verified replacement or no active caller. Preserve installed-version compatibility and credits. Compare repository assets, manifest and JS bytes, downloaded bytes, image-cache usage, and signed ARM APK size against the baseline. The current resolver ships 38 WebPs totalling 61,906 bytes. The 17 files in the old mobile thumbnail and grocery-symbol folders are already absent from the released APK, so removing them only reduces repository size. The released ARM APK is 43,873,698 bytes, including 497,272 bytes of WebP entries across the whole app. Report the measured result after corrected images and deduplication.
- [ ] **Verify the actual build and close only verified backlog items.** Recheck full mapping coverage, photo priority, fallback, catalogue and basket zoom, clean install, upgrade with an existing cache, refresh, and offline or failed remote image loads. Measure first usable thumbnail and scroll responsiveness with the same data before and after. Record the tested source and package, review the icon preview, and obtain approval before packaging. [Earlier visual samples](references/preview016-thumbnail-reconciliation.jpg)

### Multi-source price verification

- [x] **Audit nationwide coverage and repeatability.** Checked all 1,585 active branches in 253 localities and all 28 regions against the deployed prices and three official archive dates. The archive produced stable branch candidates in 74 of 108 grocery localities and a repeatable retailer presence in 94. Their publishable prices remain subject to identity, currency and validity checks. [Nationwide audit](ACTIVITY_LOG.md#23-november-2026--nationwide-price-source-audit-and-regression-check)
- [x] **Fix and replay-test the historical Burlex archive conversion in isolation.** Both hosted PostgreSQL jobs passed the guarded repair and repeat run. The SQLite cache also preserves overlapping observations from different sources.
- [ ] **Apply the sealed historical correction in production.** Verify the 1,358 affected rows and compare the current prices and unrelated observations before and after. Confirm denomination separately for other retailers and dates.
- [ ] **Dry-run two-source reconciliation before publication.** The candidate cache retains both source observations using source identity and scope in the key. Match exact product, retailer, branch or national scope, unit, currency, promotion conditions and overlapping validity. Report disagreements for review, retain the last trusted amount through its expiry, and check that retries preserve observations.
- [ ] **Pilot the grocery overlap and address the gaps.** Start with the four matched Burlex branches in Велико Търново and use data with overlapping validity. Resolve the addresses for 20 additional grocery localities with repeatable retailer presence. Check direct merchant or other verified feeds for the 14 without a repeatable chain and locality match, and preserve alternate collection when a retailer drops out of the archive.
- [ ] **Add eligible technology and fuel feeds.** Technology currently reaches only 10 of 55 store localities. Find more authorized retailer feeds. Technopolis returned HTTP 403 on the source access check. Fuel chain estimates reach every fuel locality. Add station prices and premium grades separately through authorized feeds such as Fuelo after reviewed station and fuel mappings.

### Repository rename

- [ ] **Rename the existing GitHub repository to `Per5on/spestovnik` when reprioritized.** The owner deferred the rename. Approve and deploy the receipt worker compatibility patch first. GitHub’s repository settings endpoint returned HTTP 403 for the current integration, so use a session with repository Administration write access. After the rename, verify repository ID `1457549969`, update the Git remote and current links, and confirm that the scheduled receipt worker authenticates with the new name. [Compatibility PR](https://github.com/Per5on/spestoslav/pull/25)

### Historical defect remediation

- [x] **Receipt review product and branch selection.** Restored the selectors after the refresh refactor. The end-to-end browser test passed upload, Bulgarian OCR, matching, moderation and removal.
- [x] **Receipt upload recovery.** Preserve the image if the database commits and the response is lost. Keep cleanup before a known failed commit and verify that repeating the same request returns the original receipt. Regression tests cover a lost commit response and a pre-commit database failure.
- [ ] **Receipt orphan audit.** Prepare the report-only inventory pass against disposable or read-only storage. Validate age, scope and database references before proposing any cleanup.
- [ ] **Price gaps and refresh.** Keep the current focus on coverage gaps and expiry. Validate the Пловдив grocery source and the recurring publication path in the build 016 plan before treating them as resolved.
- [ ] **Live recovery and feedback.** Verify managed expiry, revocation and mail delivery through the existing account and email checks above.

### Future subscriptions

- [x] **Prepare the payment and subscription plan.** Document the Plus proposal, pricing hypotheses, Play Billing architecture, and release checks. [Subscription plan](SUBSCRIPTION_PLAN.md)
- [ ] **Review the proposal.** Confirm tiers, prices and the supported alert coverage before implementing checkout or provisioning payment services.

## 23 November 2026 — next commit and beta checklist

- [x] Consolidate catalogue and receipt-review helpers, tidy imports, and add the pinned Ruff CI check. Preserve historical documentation entry points.
- [x] **Expired price submissions in the candidate.** Submission responses derive `EXPIRED` for elapsed pending observations. The admin queue filters them before pagination. Both list endpoints stay read-only, and late approval is rejected. The local regression passes.
- [ ] **Live expired-submission verification.** Recheck against a disposable PostgreSQL database and verify the behavior after backend rollout.
- [ ] **Receipt orphan sweep.** Prepare a standalone dry-run-by-default command with an explicit option for deletion. Restrict it to receipt objects, bound each pass, and confirm the object remains unreferenced before any deletion. Establish safe behavior for in-flight uploads and partial failures using disposable storage before accepting the implementation. Review only for now. The supplied patch deletes by default.

### Visual review

- [x] **Header.** Remove the logo from the header and use „Сравни и спести“ in the existing slogan position. Enlarge the slogan for smaller screens. Reduce header height and move its bottom edge up slightly. The owner approved the logo-free preview.
- [x] **Android launcher.** Restore the previous money-bag icon for Android only.
- [ ] **Product cards and thumbnails.** Reduce product and thumbnail fields by 2 pt. Unify the visual style across „Храни“ and „Техника“ and retain approved WebP output. Evaluate [Broshura.bg](https://www.broshura.bg) for both categories, checking reuse terms and product matches. Add a thumbnail database if needed. The 2 pt size reduction and six matched generated sample WebPs are implemented. Full coverage and visual consistency remain open under [thumbnail reconciliation](#thumbnail-reconciliation). [Implemented technology sample](references/next-beta-technology-implemented.png).
- [x] **Bottom message.** Use the screenshot as the reference for the illustrative-photo notice, store-load error and saved-catalogue notice. Shorten them and group the applicable notices at the bottom of the screen with 1.5 pt between lines. Show each notice under its existing condition. [Implemented footer](references/next-beta-footer-implemented.png).
- [x] **Food groups.** The first row is „Всички храни“ and „Основни храни и консерви“. The second contains „Плодове и зеленчуци“, „Месо, колбаси и риба“ and „Млечни продукти и яйца“. All other available groups, including „Подправки и напитки“, are in the trailing three-dot menu. [Implemented view](references/next-beta-food-implemented.png).
- [ ] **Fuel controls.** Remove „Обнови“ and arrange all five fuel choices in one row. Show local petrol stations and prices for the selected fuel. Remove product search, cart actions and fuel participation in „Сравни цените“. Keep product search and add-to-cart in „Храни“ and „Техника“ only.

Visual approval set: [Food, Technology and Fuel](references/next-beta-catalogue-review.png) · [Food overflow open](references/next-beta-food-groups-mock.png) · [Header and all three footer notices](references/next-beta-no-logo-header.png). The contact-sheet thumbnails are generated, illustrative WebPs. Fuel prices in the mockup are fixture values.

### Backend and beta acceptance

- [x] **Daily source checks.** The owner requested daily checks for „Храни“, „Техника“ and „Горива“. A GitHub Actions workflow on the default branch checks Burlex, Techmart and KARAI at 11:17 UTC. Its report tracks the recent official grocery archive as a secondary source.
- [ ] **Price publication and backup matching.** Apply fresh observations to the live app only after verifying source date, currency, identity and locality. The Burlex and Techmart pilot prices expire after 12 hours and the KARAI pilot after 24 hours. Keep expired observations out of current totals. The archive's sampled Sofia branches are distinct from the two active Burlex pilot branches. Technology and fuel backup sources still need an authorized feed and matching coverage.
- [x] **Forgotten password candidate.** Added „Забравена парола“ to email/password sign-in and implemented Neon Auth email-code recovery. Browser fixtures verified incorrect and reused codes and sign-in with the new password. [Sign-in](references/beta-forgot-password-sign-in.png) · [Email](references/beta-forgot-password-email.png) · [Code](references/beta-forgot-password-code.png)
- [ ] **Live password recovery.** Verify receipt of the code in an authorized inbox and sign in on a new or clean device. Confirm the recovered account can reopen its receipts. The basket and preferences use device-local storage.
- [ ] **Price sources.** Start connecting groceries and technology to Broshura.bg or official merchant pages. Select the lightest reliable source per merchant and verify the location and validity of the offer. Confirm a usable station-level price source for the selected fuel. Keep unavailable prices distinct from verified prices.
- [ ] **Location scope.** Scope filters, results and prices to the selected locality. Restrict comparisons to stores present in that locality. Verify location changes and empty or incomplete coverage.
- [x] **Моят магазин directory.** Imported 231 official branch addresses in 169 unambiguous localities. Hold 66 unresolved or incomplete locator records for further review. [Official directory](https://www.moiatmagazin.bg/magazini)
- [x] **Моят магазин fallback pilot.** A current official brochure maximum fills a missing branch price for an exact product match at listed outlets. The Deutsche Markenbutter 250 g pilot is €1.69 through 6 December 2026. Actual local prices take precedence. [Franchise price terms](https://www.moiatmagazin.bg/)
- [ ] **Моят магазин offer renewal.** Review the next brochure before expiry and match additional brands, variants, packs and offer-specific outlet restrictions before publication.
- [ ] **Beta feature checks.** Treat subsequent builds as betas. Verify real product thumbnails and prices, locality filtering, product search, cart and price comparison, barcode scan, receipt flows, feedback with email delivery, login, and the other planned features in the [handoff](CODEX_HANDOFF.md) and project documentation. Record fixture results separately from live acceptance. Run the beta candidate against its live API with simulation mode off. Verify live reads, location-specific data and end-to-end authenticated workflows before requesting APK approval. The „данните и изпращането са симулирани“ notice stays on fixture previews only. Keep real outage, missing-price and catalogue notices available in the live app.
- [ ] **Release gates.** Capture visual evidence for user-facing changes in the automated checks. Review the code and run backend and mobile dry tests before committing. Package the APK after explicit approval. Keep the cleanup, expired submissions and receipt sweep tasks above in scope.

### Source checks — 23 November 2026

| Source | Observed | Next check |
| --- | --- | --- |
| [Kaufland offers](https://www.kaufland.bg/aktualni-predlozheniya/oferti.html) | The public store-specific feed for Sofia branch BG1000 returned article IDs and validity dates. | Join only offers supported by the selected branch and validate the matching displayed price and any loyalty conditions. |
| [Technopolis sample product](https://www.technopolis.bg/bg/Smartfoni-i-mobilni-telefoni/Smartfon-GSM--MOTOROLA-EDGE-70-FUSION/p/509669) | The official page exposes a structured EUR price and a store pickup option. | Confirm branch-level availability and whether the online price also applies in the branch before including it in a local comparison. |
| [Моят магазин locator](https://www.moiatmagazin.bg/magazini) | The public locator returned 288 records. The site says participating retailers set their own selling prices and promotional scope can vary by store. | Validate and deduplicate addresses against canonical localities. Check participation per offer. |
| [Broshura.bg terms](https://s3-eu-west-1.amazonaws.com/public-legal-docs.offerista/offerista-bg/en/tou.html) | The published terms restrict copying significant parts of the database. | Confirm reuse permission before a bulk import or redistribution of catalogue images or data. |
| [Fuelo](https://api.fuelo.net/) | The app repository has a station-price collector and known station listings. The collector requires an API key and eligible plan. | Verify plan coverage and freshness with authorized access. |

## 22 November 2026 — owner TODO

- [x] Drop x86_64 Android packaging and the hosted x86_64 emulator job. Retain signed ARM APK and test-signed AAB checks. Record the change in the development log. Installed Android testing moves to an ARM device.
- [x] Settings left column: Език, Тема, Размер на шрифта. Right column: Общи условия, Политика за поверителност, Изтрий данни.
- [x] Place the location field above the tabs. Keep each original category symbol above its name. Compact the stacked contents with 20 pt icons and 10 pt padding on each vertical edge.
- [x] Shrink the header and the Спестовник wordmark. Align the two slogan lines with the vertical menu and keep the wordmark visibly larger.
- [x] Use transparent, visually consistent thumbnail artwork. Use product-matched references where known and symbolic artwork where needed. Verify that tomato entries do not display banana artwork.
- [x] Горива: two static rows of content-width fuel controls. Top row Бензин 95, Бензин 98+, Обнови. Bottom row Дизел, Дизел +, Автогаз.
- [x] Capture a browser preview screenshot and report verification before Android build approval. [Browser preview](references/preview-10.5-compact-layout.jpg).
- [x] Refresh the grocery directory from the six requested official sources. T MARKET has partial coverage from verified store pages and a closure notice.
- [x] Add verified physical stores for Techmart, Зора, JAR Computers, Техномаркет, Ardes, Технополис and Вали to Търговски обекти and record the source coverage in the handoff.
- [x] Add the six requested Fuelo chains to Търговски обекти and record station coverage in the handoff.
- [ ] After the final beta and before the first release, write a concise introduction summarizing the app's verified features and functionality. Keep the reminder in the handoff.

## Pre-alpha 010 — owner requirements, 21 November 2026

- [x] Backend first: paginated nationwide merchant directory from active recorded branches, grouped by category and canonical locality, with existing branch names and addresses.
- [x] Rename Моят списък to Сравни цените in all interface languages.
- [x] Food and Technology: remove Stores and Products buttons, put light-green product search before Refresh in the same row.
- [x] Remove group headings. Use two horizontally scrollable rows with a lower-right horizontal overflow button. Technology order: All Products and TV/Computing above, Smart Home, Small Appliances and Major Appliances below, then overflow.
- [x] Replace all Technology thumbnails with bundled, coherent colorful symbolic artwork. Keep the approved Food references and use matching card presentation.
- [x] Fuel: replace Stations and Fuel buttons with a compact current-fuel selector before Refresh.
- [x] Add Търговски обекти to the upper vertical menu. List addresses by category and canonical locality.
- [x] Preserve default and saved palettes. Add #b9ceac/#f2eee7, #f8c7fb/#c181f3, #022f40/#38aecc, #a29f61/#383615, #f7da83/#073368, #edede2/#ebbdd3, #1B263B/#FF7F50, #1B263B/#F4C7C3 and #806380/#ffc6ff. Include the repeated purple pair once.
- [x] After frontend, remove demonstrated obsolete code, then audit and remove unused dependencies.
- [x] Record three checks and a successful dry run for the candidate. See the handoff and visual evidence below.
- [x] Rename Облик to Тема. Remove the image switches, ignore legacy hide preferences, bundle small WebP defaults, and keep Dark mode reachable above the palettes.
- [x] Obtain acknowledgment and verify installed Android 10 smoke, ARM APK, and test-signed AAB for the 010 build.
- [ ] Complete physical-device and live API/data acceptance, including the deployed merchant directory.
- [x] Audit missing Food and Technology thumbnails. Pilot licensed, exact-identity 160 × 140 WebPs and verify decoding, cache behavior, and size.
- [x] Extend basket comparison with current per-merchant item prices and line subtotals. Verify complete totals, missing and expired prices, price timestamps, and responsive merchant cards.
- [x] Size Храни group buttons to their labels using the same content-width principle as Техника. Verify short and long translations at narrow widths.
- [x] In both Храни and Техника, make the horizontal ⋯ open a pop-up menu matching the header's vertical ⋮ interaction. Close on selection, outside tap, or Back, and preserve the chosen group.
- [x] Remove palettes 2, 3, 4, 5, 7, 8, 10, 14 and 17. Verify retained and removed saved selections.
- [ ] Extend photo coverage beyond the seven-record representative pilot with documented reuse rights and product matching.
- [x] Unify Food and Technology thumbnail framing to match the milk, oil and sugar examples. Verify bundled photo and symbolic fallback rendering.
- [x] Distinguish same-name products using source-backed details, barcode or catalogue code. Verify search and preserve separate basket identities.
- [x] Show the dated merchant inventory if the deployed directory route is absent. Verify recovery to live results when the route becomes available.
- [x] Enlarge thumbnails on tap without leaving the app. Show representative group photography in place of sketches and preserve image credits.
- [ ] Obtain approval of the exact 10.5 candidate before APK/AAB dispatch and verify the installed Android build. Locally verified feature scope and live rollout limits are in the handoff.

[Accepted itemized comparison layout sample with simulated prices](references/itemized-comparison-preview.png)

[Browser dry-run screenshots](references/pre-alpha-010-dry-run.jpg) · [Verification and next actions](CODEX_HANDOFF.md#21-november-2026--codex-pre-alpha-010)

## 17 November — findings moved to to-do; execution candidate007

Owner authorized the following sequence; retain this006 backlog as the finding/task log, implement on `codex/preview-007`. See [dry-test evidence](DRY_TEST_FINDINGS_2026-11-17.md) and [007 plan](PREVIEW_007_PLAN.md).

- [ ] +1pt actual app text at every setting (owner clarified); all6languages/narrow widths.
- [ ] Official-source technology catalogue and Markdown identity list, target1,000 distinct products; no invented national popularity ranking.
- [ ] Seven required technology retailers and six fuel chains: verify official locators/coverage, not fabricated branches/prices.
- [ ] Offload receipt blocking work; preserve bounded upload, owner scope, idempotency and cleanup.
- [ ] Default demo off; preserve labelled opt-in and price/cache isolation.
- [x] Dry-reconcile116 CSV identities: all exist among139 Neon branches; review23 DB-only records, do not delete to force equality.
- [ ] Approved source/deployment contract alignment: live0.5 lacks candidate snapshot/auth routes.
- [ ] Stores overview without locality; verified local branches and honest zero-coverage states.
- [ ] Licensed product image sourcing/fallback; fuel/station availability.
- [ ] Faster location/request UX; warm SQL3–5ms means no justified speculative index addition yet.
- [ ] Settings black/white responsive choices; backend Feedback with real provider evidence.
- [ ] ARM64 distribution/x86_64 verification, R8/resource shrinking and derived WebP; measure real artifact.
- [ ] Three complete verification passes on final source and explicit release gate.
- [ ] Retention/purge/barcode-column/locality-column/backup deletion remain deferred, outside this implementation.

Historical006 scope follows; latest owner order above wins.

# Preview 006 backlog — 16 November 2026 (owner instruction)

**Branch:** `Test_postpreview-005` / draft PR #11. **Baseline:** published Preview 005, preserved. This is a candidate, not a released Preview 006. See Issue #10 for toolbar, feedback email, and mandatory three verification passes. Keep these work items together in the post-preview branch; do not modify the released Preview 005 artifacts.

## P0: data availability and performance (backend-first, then frontend)
- **Stores not populated:** inspect live `/api/v1/catalog`, `/api/v1/stores?locality_id=...&category_code=...` for representative Bulgarian cities, towns, and villages. Confirm database seed counts vs actual API response, active flags, locality UUID joins, category codes, pagination, deployed migrations, and production deployment version. Diagnose empty response separately from client render failures. Never fabricate branch availability.
- **Petrol stations not populated:** check `fuel` category, active retailer and StoreBranch rows, locality associations, backend API contract, and frontend category mapping. Keep fuel prices clearly unknown when no verified source exists; don't invent station locations or prices.
- **Product photos/thumbnails missing:** inspect product `image_url` data and product image relations, backend serialization, reachable HTTPS image URLs, CDN/host permissions, image fallback and caching in mobile. Test at least one real licensed/authorized image per supported category; show an explicit placeholder only when no image exists. Don't scrape copyrighted imagery without permission.
- **Slow location search:** profile real backend latency (cold start vs warm, SQL `EXPLAIN ANALYZE`, locality indexes, query limits, transliteration matching, payload size, network timings). Optimize backend filtering/indexes and bounded results first. Then optimize client debounce/cancellation, short reasonable timeout, caching of recent queries, and avoid repeated unnecessary calls. Ensure names/municipality/region still distinguish duplicates and selection works for towns and villages.
- Inspect `mobile/src/catalog/useCatalog.ts`: store fetching is conditional on `localityId` and currently returns an empty store list when no locality is selected. Confirm intended default behavior and add a useful all-store/choose-location state without lying about branch availability. Also inspect `allPages` and avoid unnecessary serial fetches; product images and fuel category may require different API paths.
- Inspect `mobile/src/location/LocationPicker.tsx`: 300ms debounce and **60-second request timeout** may contribute to perceived hangs; measure before tuning and add explicit short failure/retry UX.

## P1: Settings presentation (three-dot menu)
- In **Настройки**, use **black lettering on white background**. Settings options/choices should use simple compact button-like icons/shapes sized to approximately the font height, with thin padding between lettering and borders; no oversized illustrations.
- Settings options and choices **may be organized in two columns**, with responsive fallback to one column on narrow screens or larger accessibility font sizes. Keep minimum accessible touch targets and all six languages; do not clip labels.
- Apply to Settings screens and controls only, not global app branding.

## P1: existing Issue #10
- Shared toolbar: **Магазини/Продукти** 1pt smaller, **Обнови** gets freed width and a thin visible green border.
- **Обратна връзка**: sender/name, email address, message and submit; server-managed email to fixed `ivo77@duck.com`, never a recipient field or client-side secret. Prove actual provider acceptance/delivery; don't report success if credentials are missing.

## Verification / release gate
- **Three distinct complete green passes** on exact final source: backend unit/integration/security and DB matrix; functional UI + backend/data/image/location performance/feedback integration; release-grade native Android 10 emulator with barcode image decode and settings, stores, fuel, images, and feedback flows. Include measured latency baseline/after, sample counts and API payloads (redacted), CI links and screenshots.
- Confirm deployment/config/seeds separately from passing mocked CI tests. If live backend is empty, release remains blocked even when tests are green.
- After checks, owner may choose Preview 006 from this branch; update version metadata and produce fresh APK, not a relabelled 005 artifact. Preserve all earlier numbered releases.

## Preliminary source review (not runtime verification)
- `backend/app/catalog_api.py`: `/catalog` filters retailers by active local branches when locality supplied; verify seed/joins and branch API output.
- `mobile/src/catalog/useCatalog.ts`: no locality -> stores empty; fuel skips product loading; separate product and store fetches; allPages serial pagination.
- `mobile/src/location/LocationPicker.tsx`: 300ms debounce, 60s fetch abort timeout, clears results during every new request. These are investigation targets, not confirmed root causes.
- CI backend test success is not evidence that shared Neon has complete stores/images/stations or that Render live API responds quickly.


## 26 November 2026 — hybrid beta acceptance

- [x] Verify that search selection only shows the exact product and Enter shows every match. Check that suggestion selection leaves the basket unchanged.
- [x] Verify cache-first loading, expiry, empty-response retention, schedule gating and locality eligibility in automated tests.
- [x] Run the real-source publication pipeline and replay against disposable PostgreSQL. Record actual production and nationwide coverage separately.
- [ ] Obtain approval for the candidate source commit. Roll out recurring publication and verify that the API remains populated through expiry and renewal. Expand published offer coverage by retailer and catalogue product, using an eligible fallback when the original has no price. Test that Пловдив and Велико Търново use the same amounts for shared eligible chains.
- [ ] Activate licensed Fuelo chain data and verify current primary amounts for pairs with and without secondary coverage. Keep existing branch prices where available.
- [ ] Compare the native and existing Android scan paths on the same device, including JS startup, first usable prices, barcode latency, unrecognized images and installed size.
- [ ] Get explicit APK approval after verifying live price coverage, regression checks, and timing. [Verification and coverage](HYBRID_PREVIEW.md#26-november--pricing-and-approval-checkpoint)

## 28 November — alpha2M fuel, grocery and scanning follow-up

- [x] Restore live fuel prices for A95, diesel and LPG and verify locality-scoped readback.
- [x] Prepare the bundled fuel reference and retain last-known chain prices after an empty refresh or connection failure. Prepare authenticated Fuelo chain averages with KARAI as a fallback.
- [x] Group grocery comparison inputs, including entries already saved as exact products. Retain package sizes and use the cheapest eligible offer from each chain.
- [x] Add live banana offers from T MARKET and BulMag and verify the two prices for Варна.
- [x] Verify the four live exact GTINs and add an attributed Open Food Facts fallback for valid codes outside the catalogue.
- [ ] Activate an eligible Fuelo key with publication permission and verify real prices for Бензин 98+ and Дизел +, including restarting offline with cached offers for both grades.
- [ ] Review and roll out the combined fuel endpoint, publication readback retry and recurring fuel publisher. Verify a scheduled renewal through expiry with public readback and both live comparisons.
- [ ] Confirm camera and barcode recognition, document-scanner fallback and authenticated multipart upload on a physical ARM Android device. Repeat against the same receipt on build 017 for comparison.
- [ ] Obtain explicit APK approval for the revised candidate.
- [x] Compare by product family from the catalogue as well as the saved list. Surface every priced variant, retain package size or model, and show the lowest comparable unit price. Verify three same-chain tomato offers and router grouping.
- [ ] Expand eligible published prices across food families, technology models and retailers. Keep a variant's source identity separate so multiple offers from one chain are visible.
- [x] Place „Горива“ first and give each merchant a stable, contrast-checked name color in both comparison categories.
- [x] Bundle the reviewed startup offers and preserve recent saved offers during refresh gaps. Keep quote dates visible and give current prices priority.
