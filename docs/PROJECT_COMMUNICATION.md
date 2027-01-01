# Спестовник project communication

This is the repository record of the project conversation available through 31 December 2026 in Europe/Sofia. The older thread was unavailable when the conversation resumed. Earlier decisions are reconstructed from the owner's visible messages and the saved handoff. Earlier assistant replies are represented by their documented results where the text of the reply is unavailable. Approval applies to the specific preview, change or build named in the conversation. [Historical handoff](archive/CODEX_HANDOFF.md) · [Activity and verification log](ACTIVITY_LOG.md) · [Historical status](archive/PROJECT_STATUS.md)

## Resume from the handoff and prepare 010

- The owner could not find the previous conversation. They asked to read the handoff, then the TODO and `chatgpt/pre-alpha-009.1`, consolidate a single document, then inspect the hardening branch and report findings before implementation. The owner later directed us to continue from pre-alpha-009 with the handoff and exclude the chatgpt branch and hardening notes.
- The Android emulator action terminated with `adb` exit 255 after configuring and launching the AVD. The owner asked to rerun it with fixes, verify the checks and prepare pre-alpha_010. They then said “do not build yet.” They reserved approval for the 010 build commit until the implementation checks and dry run passed.
- Rename “Моят списък” to “Сравни цените”. Remove “Магазини” and “Продукти” from “Храни” and “Техника”. Put the light-green product search field immediately left of “Обнови”. Remove the captions “Група храни” and “Група продукти”. Use two rows of content-width group buttons and a final horizontal overflow. For “Техника”, the example was “Всички продукти”, “Телевизори и компютри” on row one, then “Умен дом”, “Малки уреди”, “Големи уреди” and overflow on row two.
- Unify the thumbnails across the app. Replace the old technology imagery with colourful, clean representations like groceries. In “Горива”, remove “Бензиностанции” and “Гориво” and align the narrower fuel field with “Обнови”. Add “Търговски обекти” to the vertical header menu, with merchants organised by category and locality and their existing physical addresses.
- Keep the default theme and add the specified palettes. The supplied pairs were `#b9ceac/#f2eee7`, `#f8c7fb/#c181f3`, `#022f40/#38aecc`, `#a29f61/#383615`, `#f7da83/#073368`, `#edede2/#ebbdd3`, `#1B263B/#FF7F50`, `#1B263B/#F4C7C3`, the repeated `#f8c7fb/#c181f3` and `#806380/#ffc6ff`.
- Put the tasks in the existing TODO. Work through the backend, frontend, obsolete code and dependencies, then run the three-way check and await build approval. The owner specifically requested thumbnail database, barcode scanner and receipt-storage checks.
- The owner approved the build commit after the findings were recorded. They requested a mock comparison across several products and merchants on “Сравни цените”, then said to wait for the build. They asked for evidence of code cleanup, dependency reduction, response time changes and removal of obsolete button code.
- The next change renamed “Облик” to “Тема” and removed the “Изображения” toggle. Keep thumbnails visible and use a small, accessible asset store. The owner approved the commit. Another emulator run failed with `adb` exit 255. The owner authorised investigation, then confirmed the build succeeded with the live device test still pending and asked for that result in the handoff.

## Preview 10.5

- Find missing recommended-size WebPs for “Храни” and “Техника” that closely represent the product. In the price comparison, show each selected product price and the total per merchant. The owner accepted the suggested visualisation and requested a sample.
- Match grocery group-button sizing to technology and use pop-ups for both horizontal overflow menus, following the vertical header menu pattern. The owner approved the ordering and visual design and requested removal of palettes 14, 17, 2, 3, 4, 5, 7, 8 and 10.
- Implement the TODO, itemised comparison and palette changes, rerun checks and report before building “preview-10.5”. Match the illustrative style of “прясно мляко”, “слънчогледово олио” and “захар” across both categories. Distinguish same-name products using a barcode or a clear product label, for example “банани” and “био банани”.
- Recheck “Търговски обекти”, which was failing to load. Make thumbnails zoomable on press if possible and use a representative photograph. The owner approved the commit with an explicit disclosure that images are illustrative, then approved the revised version.
- The release build failed while resolving `com.google.code.gson:gson:2.9.1` via the Foojay 0.5.0 dependency at Android `settings.gradle` line 21. The owner provided a further Expo Camera emulator log and noted recurring regressions. They authorised the fix.

## Alpha Preview 10.6 and Preview 010.7

- Drop Android x86_64 and record it in the development log. Place language, theme and font size in the left settings column, and terms, privacy and data deletion in the right. Move location above the categories. Shrink the header and make the app name clearly larger than the two-line slogan. Use correctly matched symbolic thumbnails without a background. The owner specifically reported banana thumbnails appearing on other items, including tomatoes.
- Keep a two-row fuel selector, with “бензин 95” and “бензин98+” preceding “Обнови” and remaining fuel types on row two. Provide a visual preview. Record that the concise introduction describing the app and features is to be written after final beta and before first release. Add the work to the TODO for the day.
- The owner rejected category tabs without the original icon-and-label arrangement. Restore both, then preview at 4 pt padding, followed by 10 pt. The owner asked for a visual preview, with no APK run. They settled on 20 pt icons and 10 pt padding and requested the decision in the handoff without another preview.
- Research official grocery locations for Kaufland, Lidl, BILLA, Fantastico, T MARKET and METRO and add them to “Търговски обекти”. The retailer links were supplied in the conversation. [Branch sources](../data/retailer_source_registry.csv)
- Add technology branches for Techmart, Зора, JAR Computers, Техномаркет, Ардес, Технополис and Vali. The owner supplied official retailer pages and 14 Techmart branch names. Add Rompetrol, Lukoil, Petrol, Shell, Eko and OMV stations using the supplied Fuelo brand pages. Record both in the handoff. [Saved branch inventory](../data/store_branches_seed.csv)
- Recheck the day's changes before the approved “alpha-preview10.6” commit build. The owner requested a visual preview and corrected the fuel layout. Anchor “Обнови” at the far right and add “Дизел” on the first row when space permits. Distribute the fuel labels across the row without crowding. The owner asked whether the physical stores and stations had been added and selected the left fuel-toolbar version for the commit. [Approved fuel toolbar](references/alpha-preview10.6-fuel-toolbar.png)
- Suggest a memorable purpose-fit name and logo. The owner asked for a Bulgarian cultural reference and found the two price tags with a check mark too generic. They requested more attractive colours, then an alternate eye-shaped symbol inside the шевица. They chose the preceding version, reviewed further proposals and approved the selected launcher and header artwork for that candidate.
- The owner confirmed 10.6 was installable. They requested 8 pt tab padding, the approved far-right “Обнови” arrangement missing from that APK, the new logo and all outstanding approved changes. They requested a summary before commit, then a slightly narrower, highlighted location field and a preview before approval. They approved and requested a code review and cleanup, then Preview 010.7 based on 10.6, and asked to resume where work stopped. [Preview 010.7 checks](PROJECT_STATUS.md)

## Next beta preparation

- Review the uploaded `cleanup.patch` and `bugfixes.patch` for applicability. The owner approved the cleanup, imports, shared helpers and Ruff. They requested a check of expired submissions and receipt orphan cleanup, adding successful work to the next commit tasks without executing the sweep.
- Restore the old logo and change the slogan to “Сравни и спести”. Increase its legibility and shrink the header. The owner clarified the restored logo belongs only to the Android launcher and reported seeing an unwanted header logo in the first correction. The corrected header was accepted.
- Shrink product and thumbnail fields by 2 pt and unify their representation style. The owner suggested Broshura and WebP for both catalogues. For the next beta, connect real price sources, keep comparison, search and cart locality-bound, and dry-test authenticated and guest workflows including scan, receipts and feedback. Add “Моят магазин” if still missing. The owner supplied its store locator and accepted either official retailer pages or Broshura for prices.
- Put “Основни храни и консерви” after “Всички храни” and move “Подправки и напитки” into overflow. The owner approved the overall visuals and refined “Храни” to two buttons on the first row and three on the second. They reported the old cached thumbnails, then accepted the photos. They corrected the footer position again. The original three notices were the illustrative-photo disclosure, store-load failure and saved catalogue status. Put the concise notice at the bottom and use 1.5 pt spacing between lines. Hide “данните и изпращането са симулирани” in the verified live beta.
- For the next beta fuel view, remove “Обнови”, use a single row of five fuels and show stations for the selected fuel. Remove product search and the basket from fuel. Retain search and basket for “Храни” and “Техника”.
- The owner requested a concrete status and any actions needed from them. Visual previews come before including changes in the APK commit. APK approval remains explicit and follows backend verification, code checks and dry testing. [Beta checklist](PREVIEW_006_BACKLOG.md)

## Live data and locality rule

- Initial live Sofia checks found zero current prices, technology branches and petrol stations. Both catalogues returned 1,000 records without image URLs. The owner asked to fix live availability using the existing sources.
- Owner clarification. “Even if there are no local prices, you can still use the main online publication prices. the important is to have a store in that local area - the prices are indicative”.
- The Sofia import was tested and replayed on an isolated Neon branch before applying it to the shared preview. The public API returned 34 technology branches from seven retailers and 113 stations from six chains. Seven licensed WebP links were confirmed across the two catalogues. The initial grocery source batch yielded 875 regular branch prices from Burlex in Банишора and Лозенец. Its public table declares the BGN-to-EUR conversion.
- The five exact Techmart offers were confirmed from official product structured data and tested against the public API. The deployed comparison route leaked them into Мадан, where the merchant had no listed branch. The pilot batch was immediately expired in the shared database. The separate backend change restricts both retrieval and comparison to active local stores and keeps itemised prices and totals with the quote scope intact.
- The owner said, “Keep all communication history in the repository as it reflects the project changes made.” Add incoming decisions, outgoing status, approvals, disagreements, reported failures and verification results here as work continues. Keep the concrete evidence and next action in the activity log. [Activity log](ACTIVITY_LOG.md)

- The backend-only fix passed both SQLAlchemy CI jobs and was merged and deployed to Render. The live Sofia check returned five Techmart offers and a two-item total of €303.99. The same comparison and offer listing returned no Techmart result for Мадан. The merchant directory now returns 285 active entries, including all 193 Sofia entries. A two-item grocery comparison produced complete local quotes from each Burlex address. [Backend PR and checks](https://github.com/Per5on/spestoslav/pull/22)
- Sofia also returned 17 published chain-level fuel prices, covering six chains and three of the five fuel choices. The app candidate keeps a station quote when available and labels chain values as “Ориентировъчна цена за веригата”. Petrol 98+ and Diesel+ have no feed values in this pilot. [KARAI source and licence](https://karai.bg/fuel-prices/indeks#metodologiya)
- The source refresh commands are recorded for repetition. There is no scheduled job yet. Coverage beyond the pilot and the remaining live workflow checks are beta acceptance tasks. No APK was built.
- The candidate was checked through a browser against the deployed API. The comparison and fuel previews show the live quote labels. The fuel selector keeps all five choices on one row at 320 px in every supported language. [Comparison](references/beta-live-sofia-comparison.png) · [Fuel](references/beta-live-sofia-fuel.png)

## Grouped fuel results

- The owner asked to show one indicative fuel price per chain, with a count such as “15 клона” or “8 клона”, and to show any different station price as an additional entry. The count covers the selected fuel and locality. A confirmed station price that differs from the estimate appears below it with its address.
- The web preview used the live Sofia inventory of 113 stations across six chains. EKO appeared once at €1.51/L for 27 branches. A test-only €1.49/L station price appeared with its address, reduced the estimate group to 26 branches, and disappeared when the selected fuel changed to diesel. [Grouped fuel preview](references/beta-live-sofia-fuel-grouped.png)
- The owner asked to continue the checks. After fixing the browser scanner's message for a denied camera stream, the full isolated workflow passed for barcode scanning, sign-in, receipt upload, Bulgarian OCR, review, deletion and manual barcode fallback. Live signed-in acceptance and feedback delivery remain open.

## Refresh and recovery requirements

- The owner specified automatic price checks twice per week for „Храни“ and daily for „Горива“. They asked for a forgotten-password option to regain sign-in access when changing devices, and said they would report the physical-device check.
- The audit confirmed that the deployed app has no reset entry point and the configured Neon Auth provider lists reset endpoints. The grocery pilot's 12-hour freshness window is shorter than the interval between checks. Scheduling, the display of price age and the live recovery flow remain open. [Beta checklist](PREVIEW_006_BACKLOG.md#backend-and-beta-acceptance)

## Daily checks and forgotten password

- The owner changed the cadence to daily for „Храни“, „Техника“ and „Горива“, asked for alternative sources that can become backups, and requested implementation and a visual preview of „Забравена парола“. The owner will specify the final checks after this work is confirmed.
- The daily checks and the official grocery archive probe passed locally. The workflow was added to the default branch and keeps reports for each category. The first hosted run passed. [Hosted checks](https://github.com/Per5on/spestoslav/actions/runs/45184089105) Techmart and Technopolis were matched by GTIN on one handset. The archive has distinct Sofia Burlex branches. Eco Petrol publishes its own chain prices, and station-level Fuelo needs eligible access and source mapping.
- Browser fixtures confirmed invalid and consumed password codes and successful sign-in with the new password. Live email delivery remains to be checked. [Sign-in](references/beta-forgot-password-sign-in.png) · [Email](references/beta-forgot-password-email.png) · [Code](references/beta-forgot-password-code.png)

## Public sources and app responsiveness

- The owner requested a public-portal audit, code cleanup and options to reduce database size and interaction delays. Confirmed the available sources and reviewed metadata and pricing identity. The shared database measured 15 MB, with small estimated bloat. Prioritized narrower requests, search indexing and measured device performance. [Audit](CODEX_HANDOFF.md#public-data-and-responsiveness-audit)
- The candidate's confirmed prices rendered while a secondary source was held. Indexed search matched the prior ordered results and was faster in desktop filtering measurements. Shared data and deployed behavior have not been changed by this candidate.

## Beta_10.8 data, build and changelog

- The owner requested the reviewed public-data import, a small batch of exact GTINs for live scanning, verification and the Beta_10.8 commit. They also requested a changelog of all versions after the build.
- Tested and replayed the import on a disposable branch. Applied six official locality mappings, four corroborated GTINs and 1,358 historical КЗП grocery observations to the shared database. Current prices and existing entities were preserved. [Handoff](CODEX_HANDOFF.md#beta_108-public-data-pilot) · [Changelog](../CHANGELOG.md)

- While Beta_10.8 was packaging, the owner requested „Трети страни“ inside „За приложението“ and asked that data and app credits move there. The normal catalogue and fuel views still show merchant names, price scope and the illustrative-image notice. The candidate includes grouped links to data, address, image and software sources. [Browser preview](references/beta-10.8-third-parties.png)

- Delivered Beta_10.8 build 014 with the new credits section and the changelog for all 14 recorded versions. The signed ARM test APK for source `cb8d736` passed Android CI for `arm64-v8a` and `armeabi-v7a`. Both hosted PostgreSQL jobs passed. Physical installation and camera scanning are pending. [APK artifact](https://github.com/Per5on/spestoslav/actions/runs/45191123258/artifacts/14826956549) · [Android run](https://github.com/Per5on/spestoslav/actions/runs/45191123258) · [Backend checks](https://github.com/Per5on/spestoslav/actions/runs/45191136452) [Changelog](../CHANGELOG.md)

## Beta_10.8 follow-up review

- The owner asked whether the findings in `check_and_verify.docx` apply. Reviewed the document as assessment material and recorded applicable release work and corrections in the [activity log](ACTIVITY_LOG.md#23-november-2026--beta_108-document-review).

## Bug-fix build 015

- The owner confirmed that prices were not populating and authorized the bug-fix build. They asked for expiry, password policy, attempts and search limits to be reassessed, a cached database to be created from collected data, and `docs/12.docx` to be removed from the pack. [Build notes](BUG_FIX_015.md)

Delivered the build 015 pack with the APK, SQLite base and checksums. The four-hour price publisher and authentication safeguards remain staged. [APK artifact](https://github.com/Per5on/spestoslav/actions/runs/45210084849/artifacts/14836831458) · [Android checks](https://github.com/Per5on/spestoslav/actions/runs/45210084849) · [Backend checks](https://github.com/Per5on/spestoslav/actions/runs/45210224790)


## Велико Търново device report

- The owner confirmed that build 015 installs and that the camera appears to work, and reported no visible prices in Велико Търново. Verified the local coverage gap and published 2,713 validated grocery branch prices from the Burlex public table. Technology coverage remains open. [Verification record](ACTIVITY_LOG.md)

- The owner confirmed that prices appeared after refreshing build 015 on their phone in Велико Търново.


## Nationwide directory validation

- The owner asked to finish the interrupted nationwide run after reporting widespread missing prices. Completed isolated import and duplicate-free replay of the 1,563 reviewed records. Recorded the remaining grocery price gap and live rollout status. [Evidence](ACTIVITY_LOG.md#23-november-2026--nationwide-directory-validation)


## Nationwide rollout and build 016

- The owner asked to implement the nationwide validation findings and prepare the next build. Published the directory, verified Пловдив fuel and technology and prepared build 016 for packaging. Grocery price coverage remains open in Пловдив. [Rollout record](ACTIVITY_LOG.md#23-november-2026--nationwide-rollout-and-build-016)

- The owner requested that the next steps be written in the TODO and the future release changelog. Build 016 is listed as unreleased. [Release TODO](PREVIEW_006_BACKLOG.md#build-016-release-plan) · [Changelog](../CHANGELOG.md#unreleased--build-016--app-059)


## Subscription plan and remediation focus

- The owner requested a future subscription plan and asked that remediation focus on historical errors. Prepared the plan and began remediation with the receipt commit-response failure. Retained the existing release and rollout status in the TODO. [Subscription plan](SUBSCRIPTION_PLAN.md) · [TODO](PREVIEW_006_BACKLOG.md#historical-defect-remediation)

- The owner reported a default-theme flash on launch with a custom theme selected. Added the startup fix to candidate 016 and recorded the Android cold-start check in the release TODO.

- The owner reported slow catalogue loading and uneven refresh across tabs, with „Горива“ the slowest, and requested background sync. Candidate 016 now opens with saved catalogue data, refreshes all three tabs through the same path and schedules Android background sync. The browser test showed a saved A95 price before the delayed network response and replaced it with the fresh response. Background execution and performance on a phone will be checked after build approval. [Verification](ACTIVITY_LOG.md#23-november-2026--catalogue-loading-and-android-background-sync)


## 23 November 2026 — release notes and repository name

The owner wrote:

> amend the todo and the changelog for the future release with the fixes  including the pull-to-refresh. Change the name of the repository to Per5on/spestovnik
> Keep the history of this chat

- Updated the build 016 release TODO and changelog with the fixes, the completed checks, and the remaining phone checks. The catalogue fixes include pull-to-refresh in all three tabs, faster repeat loads for fuel, and Android background sync. The previous exchange and test results are preserved in the project logs. [Release TODO](PREVIEW_006_BACKLOG.md#build-016-release-plan) · [Changelog](../CHANGELOG.md#unreleased--build-016--app-059)
- GitHub returned HTTP 403 for the repository settings write. The live receipt worker still authenticates using `Per5on/spestoslav`. Prepared a draft compatibility patch so the same repository can authenticate under either name during the transition. The rename awaits production rollout approval and GitHub settings access. [Compatibility PR](https://github.com/Per5on/spestoslav/pull/25)


## 23 November 2026 — thumbnail database and post-build backlog

The owner wrote:

> the name is not that important, you can leave it as pending.
> the product thumbnail database is still not active or not populating ... and is not unanimous, universal or similar as visual images. it has to be reconciled and ready for use ... inspect and add to the todo and the changelog. After the build, mark the backlog which issues have been resolved

- Deferred the rename. Verified the seeded symbol database, the absent public manifest, the live image coverage and the mix of bundled styles. Added the reconciliation work to the TODO and future changelog. The backlog will close each item after verification on the relevant build. [Inspection](ACTIVITY_LOG.md#23-november-2026--thumbnail-database-and-visual-reconciliation)


## 23 November 2026 — approved thumbnail fix and price-source review

- The owner asked for the thumbnail fix itself. Implemented a common WebP pack, versioned API delivery and bundled fallback. The owner approved the visual samples and requested the update in the upcoming changelog. [Approved preview](references/preview016-thumbnail-reconciliation.jpg) · [Changelog](../CHANGELOG.md#unreleased--build-016--app-059)
- The owner asked whether two or more price collectors could be combined with a verification check before populating prices. Reviewed the publisher, its cache schema and available feeds. Added the matching and verification work to the TODO. [Price verification](PREVIEW_006_BACKLOG.md#multi-source-price-verification)


## 23 November 2026 — nationwide price coverage and shutdown

- The owner asked whether the two-source approach repeats across most locations, requested nationwide verification and asked that differing collection methods and findings be recorded in the upcoming changelog.
- The owner asked to check regressions and missing dependencies after the audit, then stop the work environment to save electricity. They asked whether the chat window could be closed while the run continued. The audit, verification and handoff are filed in the repository. [Audit](ACTIVITY_LOG.md#23-november-2026--nationwide-price-source-audit-and-regression-check)


## 24 November 2026 — preview-10.8.1 build approval

- The owner approved packaging the combined fixes as bug-fix preview-10.8.1 and asked for a full code, currency and regression check before the build. The candidate uses Android version code 16 and app version 0.5.9. [Changelog](../CHANGELOG.md#preview-1081--build-016--app-059)
- Completed the pre-build audit, fixed receipt review and currency regressions, and delivered the checked internal APK. Device acceptance and backend rollout remain pending. [APK artifact](https://github.com/Per5on/spestoslav/actions/runs/45352059558/artifacts/14901017390) · [Android checks](https://github.com/Per5on/spestoslav/actions/runs/45352059558) · [Backend checks](https://github.com/Per5on/spestoslav/actions/runs/45352011056)


## 24 November 2026 — next preview preparation

- The owner requested „Обнови цени“, lazy loading with 10, 15 or 20 rows depending on delay, direct cart addition from search, the password hashing method, investigation of one repeated sign-in report, document mode, QR extraction for long receipts, and a performance assessment.
- Staged the price labels, 15-row virtualization and 401 recovery. Recorded the direct-add and camera options, QR limits, and Android checks. [Next preview TODO](PREVIEW_006_BACKLOG.md#next-preview-preparation)


- The owner asked about the fuel-price loading delay after the next-preview list changes. Confirmed the difference between cached prices, list rendering and a first uncached fetch. Added a dedicated Android timing task. [Fuel follow-up](ACTIVITY_LOG.md#24-november-2026--fuel-price-loading-follow-up)

## 24 November 2026 — mock request and cold fuel priority

- The owner confirmed that caching is acceptable and identified cold start as the priority. They requested a mock of every next-preview item, explicitly including adding from search, and set a target under 200 ms. They requested the mock results before APK approval or further timing optimization.
- The mock results and remaining Android checks are filed with the release TODO. [Mock report](NEXT_PREVIEW_MOCK.md) · [Next preview tasks](PREVIEW_006_BACKLOG.md#next-preview-preparation)

## 24 November 2026 — product search follow-up

- The owner requested removal of „Приложи“ and „Изчисти“ and their code, direct cart addition by selecting a product, and a full matching list on Enter. They requested another mock and a before-and-after delay comparison. [Search mock and timing](NEXT_PREVIEW_MOCK.md#product-search-follow-up)

## 24 November 2026 — product icon reconciliation follow-up

- The owner reported missing and misplaced product icon artwork in both tabs, including bread for biscuits and juice for beer in „Храни“, and corresponding mismatches in „Техника“. They asked to plan the fix, confirm content hashing, check the code again, remove redundant interlinks and verify that the app shrinks where possible. [Thumbnail plan](PREVIEW_006_BACKLOG.md#thumbnail-reconciliation)

## 24 November 2026 — automated verification and preview 10.9.1 plan

- The owner asked for automated checks, verification before every commit, and a measured assessment of benefit for each change. They requested that today's candidates and open work be organized as preview-10.9.1, with redundant internal dependencies and link associations removed where verified. [Release plan](PREVIEW_006_BACKLOG.md#preview-1091-bug-fix-release-plan)

## 24 November 2026 — authorize the preview 10.9.1 source commit

- The owner asked to implement the remaining fixes where a solution was available and start the commit. The source candidate includes corrected artwork assignments and consolidated fuel loading. [Candidate evidence](NEXT_PREVIEW_MOCK.md#preview-1091-fuel-and-thumbnail-checks)

## 24 November 2026 — preview 10.9.1 APK approval

- The owner approved building the APK. Packaged and verified the signed preview 10.9.1 ARM artifact. [APK artifact](https://github.com/Per5on/spestoslav/actions/runs/45425062806/artifacts/14936930787) · [Android build](https://github.com/Per5on/spestoslav/actions/runs/45425062806) · [Mobile checks](https://github.com/Per5on/spestoslav/actions/runs/45425040496) · [Backend checks](https://github.com/Per5on/spestoslav/actions/runs/45425040439)

## 26 November 2026 — resume the hybrid comparison build

- The owner requested further platform research and a side-by-side hybrid preview. Recovered the candidate on the separate hybrid branch after the earlier local checkout became unavailable. The source also includes the updated receipt and account flow from `bug_fix`. [Design and scope](HYBRID_PREVIEW.md)

- The owner clarified that prices published by their retailer or vendor are verified by the issuer. The owner then clarified that online is the sole source for product prices and the interface should show the amount without a label. The selected town is used for retailer eligibility in comparison.

## 26 November 2026 — beta acceptance and pricing correction

- The owner confirmed that explicit APK approval always applies. The owner requires backend, frontend, responsiveness and delay evidence before approving the next commit. The separate Kotlin/Expo work still needs a measured comparison against the existing Android app.
- In „Храни“ and „Техника“, selecting a search suggestion shows that exact product in the catalogue. Enter shows all matching products. Product cards provide the basket action.
- Grocery and technology prices are indicative amounts from the retailer's online publication or an eligible Broshura.bg listing. Seek an additional source when the original has no price. Load previously saved prices first and use a fixed 12-hour or 24-hour refresh schedule that also checks on app open.
- In „Горива“, preserve branch-level amounts where available. Use Fuelo's chain prices when an independent comparison is missing or differs. The source comparison is backend-only. Store addresses determine which chains have a branch in the selected locality for price comparison.
- The owner reported that prices and comparison were unusable. Beta acceptance requires working live price publication. The earlier hybrid candidate completed before cancellation and its APK was withheld. [Candidate checks and open issues](HYBRID_PREVIEW.md#26-november--pricing-and-approval-checkpoint)

## 26 November 2026 — nationwide online amounts and local retailer eligibility

- The owner corrected the wording about missing prices in Пловдив and Велико Търново. Grocery and technology use retailer-published online prices across all locations. Branch presence is only an eligibility filter on the comparison. A price for the same retailer and product stays the same when the town changes.
- Removed the candidate's conversion of branch tables into nationwide grocery reference prices. The remaining data gap is published online offers by retailer and product. Source-commit and APK approvals remain separate. [Corrected checkpoint](HYBRID_PREVIEW.md#26-november--pricing-and-approval-checkpoint)

## 26 November 2026 — recover the online publication path

- The owner asked to find publishable retailer sources or fix the rejection, verify configuration, remove redundant code, rebuild and recheck.
- Verified T MARKET's separate official online domain and added a focused API allowlist entry. The local publisher read two regular grocery offers and five technology offers back through FastAPI after publication. Removed the branch-only work from online offer monitoring and publication. Fixed manual recovery from an empty app cache. [Evidence and configuration](HYBRID_PREVIEW.md#retailer-publication-recovery)

## 27 November 2026 — make price comparison a production check

- The owner emphasized that visible prices and useful comparisons are essential, asked for the direct production fix to be verified, and asked to continue through the blockers. The accepted app still uses nationwide published retailer prices with branch presence as the comparison filter.
- Added live-source pilot coverage for a second grocery and a second technology retailer and a production check for real two-retailer comparisons. Source-commit and APK approvals remain separate. [Comparison and rollout record](HYBRID_PREVIEW.md#27-november--two-retailer-comparison-and-production-rollout)

## 27 November 2026 — source approval and grocery display names

- The owner approved the source commit and production verification. APK approval is separate.
- The owner requested simpler grocery descriptions for variants found in at most two chains, with sizes and package amounts retained. Use the lowest published matching amount per retailer and preserve exact catalogue identities.

## 27 November 2026 — third-party offer candidates and production API

- The owner asked to check third-party publications of retailer offers and recheck production access. Reviewed the source scope and freshness and restored the live retailer pilot with four grocery and six technology offers. The scheduled publisher still needs configuration for renewal. [Source and API checks](HYBRID_PREVIEW.md#27-november--production-pilot-restored-and-third-party-review)

## 27 November 2026 — source inventory and owner configuration

- The owner asked for the new and previous sources in the data repository and for instructions to configure the publisher themselves. Recorded the sources and prepared the secure setup and production verification sequence. [Price registry](../data/price_source_registry.csv) · [Feed setup](PRICE_FEED_SETUP.md)

## 27 November 2026 — direct retailer recheck and activation

- The owner configured the restricted Neon login, repository secret and category variable. The hosted read-only check confirmed the exact `groceries technology` value, a working connection and the publisher's insert permission. [Configuration check](https://github.com/Per5on/spestoslav/actions/runs/45963801361)
- The owner confirmed that original retailer price publications remain the primary source when they populate the API. Third-party copies remain a backup if direct sourcing fails. The owner authorized activation after a successful test. The hosted retailer source check passed, and all ten freshly collected prices matched the public API by retailer, source URL and amount before activation. [Hosted source check](https://github.com/Per5on/spestoslav/actions/runs/45964493567)

## 27 November 2026 — alpha2M source approval

- The owner approved the first scheduled renewal check and the second mixed-architecture alpha source commit after verification. The approved label is `alpha2M`. APK packaging still needs separate approval.
- The owner subsequently approved the signed `alpha2M` APK only after the scheduled price renewal is verified and the remaining pre-build checks pass. The grocery metadata rollout passed. The first scheduled renewal remains the sole pre-build gate.

- The owner confirmed that „Моят магазин“ should retain its available localities and actual branch-level prices where those can be sourced. Use the official locator for branch addresses. The franchise's promotional maximums do not establish an outlet's actual selling price.
- The owner clarified that when a local „Моят магазин“ price is unavailable, the app must use the current official recommended promotional maximum wherever the brochure applies. Actual branch prices take precedence. The maximum carries its own label and campaign expiry.

- The owner approved the updated alpha2M APK source with the „Моят магазин“ fallback. The scheduled price renewal and exact-commit checks are still required before packaging.

## 28 November 2026 — fuel startup, grouped groceries and scanning

The owner reported no initial fuel prices on the installed build and reiterated Fuelo as the online primary source. Initial fuel prices must be available from a cache or as dated indicative prices. Grocery comparisons must use cumulative product families such as „банани“ across origin and organic variants, while retaining package quantities and egg sizes. The owner also reported a valid scan with no catalogue result and asked for barcode, camera and upload verification. The current work preserves the signed build 019 and requires separate approval for a replacement APK.

The owner then clarified that the comparison must cover every food family and technology product type, show all priced variants from eligible chains, and make an individual product easy to compare. The tomato example uses three variants from one chain and the router example keeps the distinct model names. A saved basket is optional. The candidate opens the comparison from a product card and leads with item prices and normalized grocery unit prices.

The owner requested stable merchant colors and a modest increase to merchant-name text in the comparisons for „Храни“ and „Техника“. The owner moved „Горива“ to the first tab position and asked for prices before the first refresh. The candidate uses dated bundled and saved offers until a current price is available.

The owner requested a refreshed handoff, development log and changelog. The updated checkpoint records the signed build, the follow-up candidate, current production coverage and the pending release checks.

The owner requested removal of old, redundant repository branches and a naming proposal starting with the next APK. Removed 13 audited GitHub branches with a verified recovery bundle and proposed `0.6.0-alpha.1` for build `020`. [Cleanup and naming record](ACTIVITY_LOG.md#28-november-2026--branch-cleanup-and-next-apk-naming)

The owner asked to gather the missing WebP thumbnails and add them to the dedicated database for visualization, then asked to resume the in-progress upload. The candidate now covers all 2,000 current grocery and technology entries with representative artwork. All 110 current database hashes passed readback, and the production manifest rollout remains open.

The owner approved `0.6.0-alpha.1` as the next APK name (build `020`, Android version code `20`) and requested a feedback check. The browser form, API tests and isolated SMTP delivery passed. The live API reports feedback delivery unavailable. Production inbox delivery remains open. [Verification record](ACTIVITY_LOG.md#28-november-2026--apk-naming-approval-and-feedback-verification)

The owner asked to be notified once testing finishes and the APK is ready for approval. The build 020 metadata and local release checks passed. Approval remains pending production verification and hosted checks on the exact candidate. [Build 020 preflight](ACTIVITY_LOG.md#28-november-2026--build-020-preflight)

The owner supplied the scheduled renewal log showing a grocery readback timeout after successful publication. Later production reads found the five offers and both comparisons passed. Prepared and tested a focused retry fix for the public API verification step. [Renewal investigation](ACTIVITY_LOG.md#28-november-2026--scheduled-renewal-readback-timeout)

The owner asked for explicit progress and next-action updates, including who owns the action and whether anything is needed from the owner. The instruction is now in `AGENTS.md`. The price readback fix is in PR #30 for hosted verification and rollout on `main`, ahead of a scheduled renewal check. [PR #30](https://github.com/Per5on/spestoslav/pull/30)

The first scheduled renewal after the retry fix passed. Its logs and the later production readback confirmed all five newly published offers. The production candidate routes, feedback and exact-source hosted checks remain open for build 020. [Verification record](ACTIVITY_LOG.md#29-november-2026--scheduled-renewal-passed)

## 12 December 2026 — Three-tab experiment

ACTIVE. The owner requested inline product comparisons and private guest receipt storage on a separate Preview 022 branch. The local experiment moves the shopping list into the menu. TypeScript and the mobile unit suite passed, including filesystem simulation. Browser and physical Android checks remain pending. Next verify merchant filtering, expansion and guest capture, restart and deletion on Android before packaging.

## 12 December 2026 — Preview 023 Experimental

The owner requested hosted verification and a commit. Prepared 0.6.0-alpha.4, versionCode 23 on experiment/three-tab-comparison. Strict TypeScript and npm test passed locally. GitHub rejected the credential with HTTP 401. Next push this branch with authenticated access and run Mobile verification at its tip. Hosted checks and physical device testing are pending.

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

### 2026-12-12 · Owner phases 1–7

Local work only. Recommend isolated hosted checks before packaging or taking on more scope. Verify deployed recovery and controlled Brevo delivery, source access and real renewal readback, locality coverage, private certificate and side-by-side installation. Approval remains separate for publication, deployment, production changes and APK dispatch. Preserve Preview 023.

### 2026-12-12 · Owner decision for Preview 024 and later

The owner accepts prices from kolkostruva.bg, retailer listings, broshura.bg and Fuelo as already verified at source. One identified source is sufficient. Drop the earlier requirement for independent confirmation or a second matching quote. This includes indicative Mini Mart and technology offers. Use Fuelo first for fuel and KARAI as a fallback. A missing second source never blocks display or renewal.

Keep the source, observation date, applicable location, product model or pack, currency and promotion conditions. Show cached prices with their dates until refreshed. Label chain averages and sample offers as indicative. Continue checking import accuracy and app delivery. Release approvals and source access requirements remain in place.


## 20 December 2026 — Alpha.6 status and backlog reconciliation

The owner asked for a review of the documentation against the current Alpha.6
Preview 025 candidate, reconciliation of logs and handoff, and one consolidated
pending-task list. The current source of truth is now
[ALPHA_006_REMEDIATION_STATUS.md](ALPHA_006_REMEDIATION_STATUS.md), with
[UI_DESIGN_SPEC.md](UI_DESIGN_SPEC.md) as the visual reference.

The receipt category must be inferred from its selected store. The latest browser
failure is caused by the fixture not selecting a store before upload; the app correctly
does not render item review for an unclassified receipt. The next engineering action
is to correct that test setup, not relax the app behaviour.

The owner also reiterated that `Работно време` belongs in the three-dot menu.
It remains deliberately deferred until remediation closes and is tracked in
[issue #45](https://github.com/Per5on/spestoslav/issues/45).


### 2026-12-20 — Source-entry clarification and manual intake

Owner clarified that “register” means register the new prices in Спестовник, not create
accounts on Fuelo, Broshura or other source websites. Source acquisition is manual:
visit the source page, read the displayed offer, and transcribe the price with its
source URL and observation/expiry times. Do not scrape, crawl, automate extraction,
or bulk-copy.

A dry-run-first manual importer, JSON template and instructions were added on
`p3-a-remediation`. Scheduled external-source collection and automatic publication
workflows are disabled on that branch. Main/production schedules remain unchanged
until the branch is reviewed and merged. The importer’s backend validation tests pass
in both supported SQLAlchemy matrix jobs. Mobile browser CI is still checking the
fuel test correction. No price batch has been written to production.


## 2026-12-30 — Fresh guide and ongoing build process

The owner requested one durable document recording development from the beginning,
planning, process, changelog/handoff and production steps, so every build can be
completed and verified against a repeatable reference. Created
[docs/FRESH.md](FRESH.md) as the primary living project guide and Build 27 handoff.
The existing [CHANGELOG.md](../CHANGELOG.md) remains separate and continues to track
user-visible changes by build. Updated README and AGENTS so future continuation starts
from Fresh rather than stale historical handoff instructions.

The guide recorded the Fresh branch, Build 26 baseline and Build 27 target,
the then-known Build 27 scope, verification sequence, production safeguards and
SNG decision as still open at that time. **The SNG question was resolved by the owner
on 31 December 2026:** include IQ Card entries for Варна, Добрич and Шумен with
`THIRD_PARTY_DIRECTORY` provenance, not operator-confirmed status. The later decision
and corrected Build 27 handoff are recorded below and in [FRESH.md](FRESH.md).
No code, database, production service, scheduled workflow or APK was changed as part
of the 30 December documentation task.


## 2026-12-30 — Archive superseded documentation

The owner requested that old documents no longer needed for active work be moved
together into an `archive` folder, preserving them for reference without cluttering
the active documentation area. Moved 32 superseded top-level documents to
`docs/archive/`, retained the already archived preview records, added an archive
index, and updated the Fresh guide's links to historical handoffs. The root
`CHANGELOG.md` remains the active separate changelog. Current Fresh, activity,
communication and still-relevant technical reference documents remain outside the
archive. No application or production changes were made.


## 2026-12-31 — Build 27 corrections, approvals and working rules

The owner clarified and confirmed the following decisions, which supersede the unresolved wording in the 30 December handoff:

- `spestoslav-fresh` remains the permanent working and release branch. Build 27 is to be implemented from the exact Build 26 source commit `2049033a42019a8333e4db980546dbc208e8035d`, because the previous Build 27 candidate failed. A candidate branch is for review/testing only and does not replace the Fresh working branch.
- SNG locations **will be included**: IQ Card directory entries for Варна, Добрич and Шумен, identified as `THIRD_PARTY_DIRECTORY`, not operator-confirmed.
- BENITA scope remains as already approved and documented: use the official directory; exclude BENITA 17 while it is officially under repair; retain BENITA 22, 25 and 37 even if canonical locality mapping is missing, preserving textual locality information.
- The root `CHANGELOG.md` is to be corrected to Build 26 as the current baseline. Its historical Alpha.6 material remains historical and links to archived documents must point into `docs/archive/`.
- Remove the obsolete README shortcut to the archived audit rather than restoring the audit to the active documentation area.
- `docs/FRESH.md` is the main development document and primary source of current implementation scope and handoff. Activity and communication logs provide evidence/history; the changelog records user-visible changes; archived documents are historical references.
- The owner explicitly requires that the assistant not proceed on assumptions. If any target, scope, decision or instruction is unclear, ask before acting. Do not change branches, move/archive files, edit code, touch databases or production, merge, deploy or build unless specifically authorized.

These decisions were recorded in the active documentation on `spestoslav-fresh`. This entry records the owner's instructions; it does not imply that Build 27 implementation, tests, production operations or APK release have been completed.


## 2026-12-31 — Build 26 verification findings and Build 27 backlog

The owner asked to start per-check and regression verification of the exact
Build 26 baseline before moving to Build 27. Checks were run in an explicitly
approved temporary detached worktree at
`2049033a42019a8333e4db980546dbc208e8035d`; the permanent
`spestoslav-fresh` branch was not changed.

The owner clarified that the fuel station-price test and online-offer test are
separate paths: the station-price test explicitly selects Бензин 95 and checks
1.45 €/L, while the online-offer test retains default Автогаз and checks an
LPG offer at 1.87 €/L. These assertions must not be conflated.

The browser runner was inspected and executed. It failed before any browser
suite started because the Preview007 fixture seeder expects synthetic
`SIM Мляко 1 L` and `SIM Олио 1 L` products. The scenario API creates oil,
bread and rice but not milk; the exact synthetic milk name is absent from the
data catalogues. The owner approved recording this as a browser-regression
harness defect and continuing verification without modifying Build 26. The
seven browser suites remain not run until the fixture setup is corrected.

The owner also approved carrying dependency-security remediation as an
explicit Build 27 review item. The audit reports differ (20 vulnerabilities
from the `npm ci` summary versus 35 from `npm audit --omit=dev`); affected
dependency paths were inspected, but shipped-runtime reachability is not yet
established. No automatic fixes or dependency changes are authorized by this
record.

The detailed passed checks, skips, warning, inventory result, browser traceback
and security findings are recorded in [FRESH.md](FRESH.md) and
[ACTIVITY_LOG.md](ACTIVITY_LOG.md). Build 26 source, lockfile, database,
production services, workflow schedules and APK artifacts were not modified
or produced during this verification session.


## 31 December 2026 — browser-fixture correction applies across future builds

The owner clarified that the Preview007 browser-fixture repair is shared test infrastructure for **all future builds**, not a Build27-only backlog item. It is to be retained in the common development line and carried through when Build26-derived work is eventually transposed to `main`; this instruction does not authorize an immediate merge to `main`.

The owner authorized making the correction. The Build26-derived candidate branch had changed the barcode-backed grocery product from `SIM Мляко 1 L` to `SIM Хляб 500 g`, while Preview007 still expected milk and the workflows suite still checks the milk barcode, local prices and national offers. The fixture now keeps milk as the barcode-backed product and bread as a separate synthetic product, with explicit local-only `GroceryIdentity` rows. Existing browser assertions were not weakened.

The correction is commit `76618416648fe5f818c8ddc7a6f2922d97274c85` on `build27/rebuild-from-build26`. `spestoslav-fresh` already carries the explicit milk identity fixture. `main` currently seeds a milk-named product but lacks the explicit `GroceryIdentity` registration; carry the complete invariant to `main` when that line is next updated. No main-branch change is included here. Build26's original source commit remains unchanged. Browser suites still require a successful run on the corrected candidate before being counted as passed.


### 31 December 2026 — shared browser fixture correction carried forward

The owner clarified that the Preview007 browser fixture repair applies to all future builds and is to be transposed to `main` when the Build26-derived line is carried there, not treated as Build27-only. The shared `spestoslav-fresh` branch now explicitly registers the barcode-backed synthetic milk, separate bread, oil and rice with `GroceryIdentity` and `LOCAL_SIMULATION` provenance in commit `0278e24b147efa1fc9cfe53ad8e5117415ce2db0`. Existing browser assertions remain unchanged. `main` was inspected and still lacks the explicit identity registration; it was deliberately left untouched pending the later transposition. Verification of this new commit remains pending.


## 1 January 2027 — dependency update scope clarification

The owner clarified that the security remediation is a coordinated dependency update, not a tar-only change: when connected packages require compatible updates, evaluate and update the set together rather than changing only one package in isolation. The owner used the analogy of replacing all four wheels rather than changing only one. The committed override set therefore includes the related Expo/React Native and transitive dependency overrides alongside `tar@8.2.4`.

The coordinated dependency change was committed and pushed as `cbd372eb43604520c5f99306fd80af1c209d90d4` on `spestoslav-fresh`. Local mobile checks and Android JavaScript export completed successfully. The remaining moderate npm audit findings, exact-commit hosted CI, Build 27 implementation and APK verification remain open. No APK build or production action was authorized or performed by this documentation entry.


## 1 January 2027 — repeated owner decisions consolidated (authoritative correction)

The owner explicitly corrected the pre-check interpretation and required this information to be recorded together with the previously repeated decisions so future work remains consistent.

1. **Working branch:** `spestoslav-fresh` is the current, working and only branch for commits. Build 26 is part of that branch's history. Do not target `build27/rebuild-from-build26` for implementation commits.
2. **Automatic price checking:** the requested product behavior is a weekly in-app reminder for the automatic price-check routine. Fuelo is the fuel-price source. Do not describe this as manual weekly transcription or implement scraping/undocumented extraction. Keep the reminder, automatic check mechanism, legacy manual batch importer and price publication as separate concerns.
3. **Working hours:** UpHours (`https://bg.uphours.com/`) is the verified source because its conditions state that vendor schedules are officially confirmed. Use it as the authoritative reference and include clickable source links in the app. Keep source provenance internally, but do not display a review date or expire a schedule merely because it is 3–6 months old. The app display is static and grouped as Храни, Техника and Горива under the three-dot menu; no per-visit dynamic schedule refresh. Missing UpHours schedules must remain explicitly unknown.
4. **Fuel selectors and directory are separate:** EV and Метан are removed from the fuel selector. BENITA and SNG directory records must nevertheless remain visible and maintained. BENITA 17 is excluded while under repair; BENITA 22, 25 and 37 remain included even without canonical locality mapping, with source locality text retained. SNG IQ Card records for Варна, Добрич and Шумен are included with `THIRD_PARTY_DIRECTORY` provenance, not operator-confirmed status.
5. **Level A:** preserve source locality/settlement text and municipality/region context where canonical locality IDs are absent; retain eligible station rows rather than filtering on null locality IDs. Do not misrepresent ambiguous region-only matches as exact locality matches; retain match-level and source provenance.
6. **Build 27 identity/naming:** display name Спестовник; artifact branding Spestovnik; repository `Per5on/spestoslav`; Expo slug `spestoslav`; Android application ID `bg.spestoslav.alpha`. Build 26 is `0.6.0` build 26 ARM64-only; Build 27 is `0.6.0` build 27/versionCode 27 ARM64-only. Do not add an alpha suffix or change package identity/repository naming. Established artifact stem is `Spestovnik-0.6.0-buildNN-arm64-v8a`.
7. **Other Build 27 requirements:** remove Магазини/vendor list below search in Храни and Техника only; retain Търговски обекти; basket icon uses secondary theme colour in both themes.
8. **Feedback:** Brevo server configuration exists; sender and recipient are both `ivyovchev@gmail.com`; `FEEDBACK_DELIVERY_ENABLED=false`. Do not expose the API key or claim email delivery. A live delivery test requires separate approval.
9. **Packaging reason:** naming is already confirmed. Build 27 is not ready because `mobile/preview.json` still records build 26, implementation/data reconciliation are outstanding, and exact-final-commit hosted CI is not evidenced. Do not advance metadata prematurely. CI, APK assembly/artifact inspection and physical-device acceptance are distinct gates.

These decisions supersede contradictory historical checklist/PR wording. Follow the latest owner instruction and this consolidated record; do not ask the owner to repeat these decisions.


## 1 January 2027 — correction: weekly automatic price-check reminder

The owner corrected the previous “manual price collection” interpretation:

- The requested product behavior is a **weekly reminder from within the app for the automatic price-check routine**. “Automatic” must not be rewritten as “manual field work” or as a weekly task for the owner to transcribe prices.
- The reminder cadence is weekly (the owner said “weekly, if I am not mistaken”; retain weekly as the working requirement and verify the earlier detailed request before final scheduling).
- Fuelo is the fuel-price source.
- This does not mean scraping provider sites, parsing undocumented pages/endpoints, or publishing prices without the established safeguards. Do not conflate an in-app reminder, the automatic check mechanism, the legacy manual batch importer, and price publication; they are separate concerns.
- Existing disabled GitHub price-check workflows do not establish that the in-app reminder is implemented. Verify the app/backend scheduling path and report it accurately.

This correction supersedes the manual-field-work wording in the 1 January consolidated record and the current Build 27 handoff. Do not ask the owner to repeat it.


## 1 January 2027 — owner clarification: Fuelo visit–see–record

The owner clarified that the weekly Fuelo price task does **not** require an API connection. Fuelo is used by manually visiting the public site, viewing the displayed prices and recording the observations in Спестовник. This applies to the entire fuel chain, irrespective of selected locality. It is not scraping, a collector, API integration or automatic price publication. The reminder is fixed to Monday 07:00 EET; when offline at that time, the task must remain pending and surface when connectivity returns for the user to carry out the visit–see–record process. The previous assistant interpretation that an API connection was a prerequisite was wrong. The outstanding app work is to implement the mobile recording workflow and scheduled reminder/offline pending behavior.
