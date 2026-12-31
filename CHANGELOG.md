# Спестовник changelog

## Build 26 · app 0.6.0 · Android build 26

- Build 26 is the current accepted app-build baseline for the `spestoslav-fresh` development and release line.
- Android versionCode/build number: `26`; ABI: ARM64-only; package identity remains `bg.spestoslav.alpha`.
- Exact Build 26 source baseline for the next implementation: `2049033a42019a8333e4db980546dbc208e8035d`.
- Build 27 is the next planned build (`0.6.0`, Android versionCode `27`) and must restart from this Build 26 source baseline because the previous Build 27 candidate was rejected.
- This entry records the baseline and handoff; it does not claim that Build 27 has been implemented, tested, packaged or released.

## Historical · Alpha.6 Preview 025 · app 0.6.0-alpha.6

- Historical candidate on `p3-a-remediation`; see
  [consolidated remediation status](docs/archive/ALPHA_006_REMEDIATION_STATUS.md).
- Receipt category is inferred from the selected store and persisted on the receipt.
- App-open/foreground refresh and best-effort daily Android catalogue sync are included.
- ARM64-only APK built and verified:
  [GitHub artifact](https://github.com/Per5on/spestoslav/actions/runs/50632296912/artifacts/17368608178).
- Historical mobile verification was not green: the receipt browser fixture had to select
  a store before upload. See [run #100](https://github.com/Per5on/spestoslav/actions/runs/50642776668).
- This was an internal preview candidate, not a production or Play Store release.

This changelog records Build 26 as the current baseline and preserves previous Android previews as history. [Project activity log](docs/ACTIVITY_LOG.md) · [Historical release handoff](docs/archive/CODEX_HANDOFF.md)

## Historical · alpha2M follow-up (previously listed as upcoming)

The approved release name is `0.6.0-alpha.1` (build `020`, Android version code `20`). The local candidate is based on build 019. Verified locally with 164 backend tests, mobile and browser checks, and Android JavaScript export. Replacement APK approval and device acceptance are pending. [Development log](docs/ACTIVITY_LOG.md#28-november-2026--handoff-reconciliation-and-release-checkpoint)

- Give all 2,000 grocery and technology catalogue entries representative artwork keyed by source product code. The 160 × 140 WebP pack is bundled for offline visibility and mirrored in the thumbnail database.
- Move „Горива“ to the first tab position. Use stable, slightly larger merchant colors in each grocery and technology offer, with separate contrast-checked colors for light and dark modes.
- Bundle dated grocery and technology prices for the first offline launch. Keep recent saved prices through refresh gaps and give current quotes priority. The initial bundle includes the reviewed JAR Computers price for the TP-Link TL-WR820N.
- Show dated fuel estimates from the bundled snapshot on a cold start. Refresh from published online prices, retain last-known chain estimates through short outages, and keep individual station prices where available. Prepared Fuelo's authenticated chain feed as primary and the KARAI fallback for supported grades.
- Compare one product family directly from a catalogue card in „Храни“ or „Техника“. List the priced variants from each eligible chain, retain package sizes and model names, and highlight the lowest comparable amount. Grocery rows show the package price and the normalized unit price where known. Added direct T MARKET and BulMag banana prices and Techmart router prices.
- Look up valid barcodes in the verified catalogue first and Open Food Facts second. External identities appear with attribution and can be submitted for review.

## alpha2M · second mixed-architecture alpha · build 019 · app 0.5.12

- Signed and verified separate ARM64 and ARMv7 internal APKs from `c86efb47bcc9e38af2059cfa70991e113d37d74d` after scheduled renewal and hosted mobile verification passed. [Android build](https://github.com/Per5on/spestoslav/actions/runs/46054704600) · [Scheduled renewal](https://github.com/Per5on/spestoslav/actions/runs/46049263266)

- „Моят магазин“ uses the current brochure's labelled promotional maximum for a listed branch with no local selling price. Local prices take precedence and brochure prices expire with the campaign. The initial exact catalogue match is Deutsche Markenbutter 250 g at €1.69 through 6 December 2026.

- In the grocery candidate, variants carried by up to two chains can appear under one descriptive name. Package quantities and egg sizes remain separate. Each retailer quote uses its lowest eligible published offer.
- Selecting a suggestion shows the exact product in „Храни“ or „Техника“. Enter shows all matches. Basket actions stay on catalogue cards.
- Load still-valid cached online prices first and check twice daily, using 06:00 and 18:00 Sofia windows. Basket comparisons include only chains present in the selected locality.
- Added pilot grocery publication for T MARKET and BulMag and technology publication for Techmart and Ardes. The workflow checks that newly published amounts are available through the public API and that two eligible retailers can be compared for a shared product. Manual price refresh recovers from an empty app cache. Added optional backend corroboration of licensed Fuelo chain prices while preserving those prices on mismatches and missing secondary values.
- Activated production price publication every four hours. The first run kept four grocery and six technology offers available through the API. Direct retailer prices are primary and third-party copies remain fallback candidates. [Production refresh](https://github.com/Per5on/spestoslav/actions/runs/45964615435)
- The source checkpoint preserves the separate mixed-architecture Android package. Signed APK packaging requires explicit approval. Broader retailer coverage and physical Android performance measurements remain open. [Verification and coverage](docs/archive/HYBRID_PREVIEW.md)

## Preview 10.9.1 · build 017 · app 0.5.10

- Delivered the signed internal ARM APK from source `2726bce`. Verified the package ID, Android version code 17, ABI set, checksum and same signing certificate as 10.8.1. Size 43,965,037 bytes (+91,339 bytes). [APK artifact](https://github.com/Per5on/spestoslav/actions/runs/45425062806/artifacts/14936930787) · [Android build](https://github.com/Per5on/spestoslav/actions/runs/45425062806) · [Mobile checks](https://github.com/Per5on/spestoslav/actions/runs/45425040496) · [Backend checks](https://github.com/Per5on/spestoslav/actions/runs/45425040439)

- Added automatic mobile verification for pull requests, including strict TypeScript, fixture-based browser flows and thumbnail coverage and size reporting. Removed 17 unused mobile WebPs totalling 75,120 bytes from the repository. [Release plan](docs/archive/PREVIEW_006_BACKLOG.md#preview-1091-bug-fix-release-plan)
- The food and technology catalogue buttons now read „Обнови цени“. „Горива“ retains pull-to-refresh.
- The three catalogue tabs and basket render rows as needed, starting with a batch of 15. Search suggestions also start at 15. In Chromium, the initial grocery card count fell from 40 to 15. Android timings remain open.
- Fixed an avoidable sign-in prompt. After a protected request returns 401, the app checks the provider session and retries a safe read once if renewal succeeds.
- In „Храни“ and „Техника“, tap a search suggestion to add it directly to the basket. Press Enter or the keyboard Search key to show all matches. Removed „Приложи“, „Изчисти“ and the selection checkboxes. [Search mock and timing](docs/archive/NEXT_PREVIEW_MOCK.md#product-search-follow-up)
- Verified the browser-only receipt prototype with two image sections, a single-photo fallback and Bulgarian fiscal QR metadata. Android document capture and multipage OCR remain open.
- With an empty fuel cache and 300 ms added per API request, the browser mock took a median 359 ms from tab selection to the first price and 847 ms from navigation. A cached offline revisit took 19 ms from tab selection. Track the premature fuel empty message and the under-200 ms cold-load goal. [Mock results](docs/archive/NEXT_PREVIEW_MOCK.md)

- Corrected mismatched product artwork in both tabs and replaced uncertain group matches with a neutral thumbnail. A SHA-256 manifest prevents duplicate downloads of the bundled artwork. The live API rollout remains pending. [Thumbnail plan](docs/archive/PREVIEW_006_BACKLOG.md#thumbnail-reconciliation)

- „Горива“ now loads grades, stations and prices in one locality-scoped request when the endpoint is available. The app shows a loading indicator until the price request completes and supports older API versions. [Timing and coverage](docs/archive/NEXT_PREVIEW_MOCK.md#preview-1091-fuel-and-thumbnail-checks)

## Preview 10.8.1 · build 016 · app 0.5.9

- Delivered the signed internal ARM APK from source `d1a6a2d`. Verified Android version code 16, app version 0.5.9, both ARM ABIs and the downloaded SHA-256. Physical-device acceptance remains open. [APK artifact](https://github.com/Per5on/spestoslav/actions/runs/45352059558/artifacts/14901017390) · [Android checks](https://github.com/Per5on/spestoslav/actions/runs/45352059558) · [Backend checks](https://github.com/Per5on/spestoslav/actions/runs/45352011056)

- Published the nationwide directory with 1,585 active branches. In Пловдив, live checks found five indicative technology offers and 17 indicative fuel offers. Current grocery prices for the city are still pending.
- Added a notice in the grocery and technology tabs when the selected town has no current prices. Included four reviewed Велико Търново branches in the staged grocery refresh. [Live browser preview](docs/references/preview016-plovdiv-grocery.png)
- Added Android pull-to-refresh in „Храни“, „Техника“ and „Горива“. All three tabs use the same refresh path.
- Speeded up repeat catalogue loads, especially „Горива“. Show saved products, shops and valid prices for the selected town while updates arrive, and prepare the other tabs after the current tab loads.
- Added Android background sync for public catalogue and price data. The job requests a one-hour minimum interval and runs when Android schedules it and a network is available.
- Fixed a startup flash by restoring the saved palette and dark mode before showing the first app screen. Android holds the splash until that screen is laid out.
- Restored product and local store selection during receipt review after the catalogue refresh changes.
- Fixed candidate receipt upload recovery after a lost database commit response. Retries with the same request key can recover the saved receipt and its photo. Backend rollout is pending.
- Mobile tests, Android configuration, live browser checks and both hosted PostgreSQL jobs passed for source `dcbdea2`. [Rollout checks](https://github.com/Per5on/spestoslav/actions/runs/45249343835)
- A delayed browser fixture rendered the saved Sofia A95 price in 140 ms, updated it after the new response and removed it when the town changed. Mobile checks, Android JavaScript export and both hosted PostgreSQL jobs passed for the catalogue changes in `504f36b`. On-device verification, including pull-to-refresh and background job execution, remains pending. [Catalogue checks](https://github.com/Per5on/spestoslav/actions/runs/45254713574) · [Release TODO](docs/archive/PREVIEW_006_BACKLOG.md#build-016-release-plan)

- Replaced mixed thumbnail fallbacks in „Храни“ and „Техника“ with 33 consistent representative WebPs. The preview approved by the owner shows separate artwork for tomatoes, bananas, kettles and coffee machines. The app uses a versioned image manifest and the same bundled artwork during outages. Existing product-linked photos and the illustrative-image notice are retained. Live API rollout and installed-app acceptance remain pending. [Approved preview](docs/references/preview016-thumbnail-reconciliation.jpg)

- Corrected BGN-to-EUR normalization for the sealed Burlex historical archive. Added a repeatable repair restricted to that imported history, plus currency checks for basket quotes, explicit Bulgarian receipt euro labels, and the indicative fuel feed. The production history repair requires a separate rollout.
- Updated the price refresh cache to retain independent observations for the same offer and timestamp. The nationwide source rollout and automatic conflict review remain open.

### Nationwide price-source audit · 23 November 2026

Read-only check of 1,585 active branches in 253 localities and all 28 regions. The live figures below use each category’s directory as the denominator.

| Category | Localities with eligible live prices | Collection decision |
| --- | --- | --- |
| „Храни“ | 2 of 108, six Burlex branches | Use the official archive as a broad baseline after currency, branch, and product verification. Keep direct merchant collection for freshness and gaps. |
| „Техника“ | 10 of 55, five Techmart indicative offers | Add independently verified retailer feeds. Separate each merchant’s offer and compare exact GTIN or model and variant. |
| „Горива“ | 241 of 241 with indicative prices | Use the KARAI chain feed countrywide where an active local branch exists. Its fresh source covered A95 and diesel in 241 localities and LPG in 236. Station-level prices and premium grades need another source. |

- Compared the official grocery archives for 15, 21 and 22 November. The same 314 branches in 74 of 108 grocery localities were address or reviewed-label candidates on all three dates. The same 94 localities had at least one retailer and official locality match. Those 94 include 20 localities that need further branch matching. Fourteen lacked a repeatable retailer and locality match. Kaufland appeared in the 21 November archive and was absent from the other two samples. [Official archives](https://kolkostruva.bg/opendata)
- The archive and the direct Burlex feed overlap at four reviewed branches in Велико Търново. All 2,711 matched amounts from the 22 November archive agreed with their current counterparts after BGN-to-EUR conversion. Their dates differ, so same-window corroboration is still pending. The two live Sofia pilot branches were different from the two archived Sofia branches.
- **Historical currency regression.** The reviewed Burlex archive importer treated raw BGN amounts as EUR. Two live history samples showed 4.29 stored where the converted price is €2.19. The scoped repair passed the disposable PostgreSQL replay check. The 1,358-row production history correction remains open. The 3,588 current grocery prices audited came from the separate direct Burlex collector. [Burlex source](https://burlex.bg/kolkostruva/)
- Verify source, currency, product, branch or offer scope, and validity before populating prices. Retain both observations and report disagreements before publication. Each feed needs an explicit freshness rule and a documented fallback for outages or missing locations. [Price verification TODO](docs/archive/PREVIEW_006_BACKLOG.md#multi-source-price-verification)

## Bug fix · build 015 · app 0.5.8

- Added missing verified branches for Varna and Veliko Tarnovo and published a fresh KARAI fuel update. The catalogue now surfaces priced products first and refreshes price data on resume.
- Added price-cache generation, staged scheduled publication, source error handling and review-queue expiry checks.
- Added candidate API limits for sign-in, password recovery and locality search. Removed `docs/12.docx` from this revision. [Build and rollout notes](docs/archive/BUG_FIX_015.md)
- Verified the signed ARM APK and both hosted PostgreSQL jobs. [APK artifact](https://github.com/Per5on/spestoslav/actions/runs/45210084849/artifacts/14836831458) · [Android checks](https://github.com/Per5on/spestoslav/actions/runs/45210084849) · [Backend checks](https://github.com/Per5on/spestoslav/actions/runs/45210224790)

## Beta_10.8 · build 014 · app 0.5.7

- Grouped fuel prices by chain and local branch count. A confirmed price that differs appears with the station address.
- Added email-code password recovery to sign-in. Verified the full flow with a simulated inbox. Live recovery still needs the backend rollout and an authorized test inbox.
- Added daily grocery, technology and fuel source checks on the default branch. Scoped the current-price request by category in the beta backend, separated confirmed price loading from indicative prices, and indexed product search.
- Imported six NSI locality codes, four corroborated handset GTINs and 1,358 dated КЗП grocery observations into the shared database. The live barcode API resolved all four codes and their zero-padded aliases. The price archive is historical and has no effect on current quotes.
- Added „Трети страни“ under „За приложението“ with credits for data, merchant addresses, images, libraries and services. Catalogue and fuel views retain price scope and image notices. [Browser preview](docs/references/beta-10.8-third-parties.png)
- The browser decoded one new GTIN from an image and returned the matching product through the live API. The first ARM candidate passed packaging and is superseded by the credits update. [First candidate run](https://github.com/Per5on/spestoslav/actions/runs/45188561983)
- The signed ARM test APK for source `cb8d736` passed Android CI for `arm64-v8a` and `armeabi-v7a`. Both hosted PostgreSQL jobs passed. Physical installation and camera scanning are pending. [APK artifact](https://github.com/Per5on/spestoslav/actions/runs/45191123258/artifacts/14826956549) · [Android run](https://github.com/Per5on/spestoslav/actions/runs/45191123258) · [Backend checks](https://github.com/Per5on/spestoslav/actions/runs/45191136452)

## Preview 10.7 · build 013 · app 0.5.6

- Reduced tab padding to 8 pt, placed the refresh control at the right edge of the responsive fuel toolbar and highlighted the narrower location field.
- Applied the market-scale launcher and header artwork used in this preview.
- Android CI passed APK signing and both ARM ABIs, plus validation of the test-signed bundle. [Android run](https://github.com/Per5on/spestoslav/actions/runs/45062475962)

## Preview 10.6 · build 012 · app 0.5.5

- Added the two-column Settings layout, icon-and-label category tabs, two fuel rows and the larger saved national merchant directory.
- Switched APK packaging to ARM. The owner confirmed the existing 10.6 APK installed. [Android run](https://github.com/Per5on/spestoslav/actions/runs/45039195640)

## Preview 10.5 · build 011 · app 0.5.4

- Added itemized basket comparisons, pop-up category groups, palette removals and product-matched representative thumbnails.
- Added the dated directory fallback, zoomable photos and the illustrative-photo notice. The hosted Android job passed after earlier runner failures. [Android run](https://github.com/Per5on/spestoslav/actions/runs/44930361440)

## Pre-alpha 010 · app 0.5.3

- Renamed the list tab to „Сравни цените“, simplified catalogue controls and added the merchant directory.
- Renamed the appearance menu to „Тема“ and made thumbnails always visible. Android CI passed emulator smoke, ARM package verification and test-signed bundle validation. [Android run](https://github.com/Per5on/spestoslav/actions/runs/44923545071)

## Pre-alpha 009 · app 0.5.2

- Added theme choices, symbolic thumbnails and guest and authenticated data-deletion workflows. Native smoke and ARM packaging passed. [Android run](https://github.com/Per5on/spestoslav/actions/runs/44348096077)

## Preview 008 · app 0.5.1

- Improved catalogue loading, locality ordering, account error and session handling, receipts, and Android packaging checks. The corrected Android run produced a verified APK. [Android run](https://github.com/Per5on/spestoslav/actions/runs/44309388382)

## Preview 007 · app 0.5.0

- Added source-backed grocery and technology catalogues, sample photos, five fuel selections and private receipt workflows. Android smoke exercised camera and barcode decoding. [Android run](https://github.com/Per5on/spestoslav/actions/runs/44149787807)

## Preview 006 · app 0.4.0

- Development candidate for catalogue and Settings refinements, locality performance, and feed and feedback readiness. Backend CI passed the recorded candidate. The follow-up Android job passed and skipped publication. [Candidate Android run](https://github.com/Per5on/spestoslav/actions/runs/43871290741)

## Preview 005 · app 0.3.0

- Added grocery workflows, image barcode decoding, camera and permission handling, and private receipts with OCR. Feedback moved under About.
- Published as an Android prerelease after the corrected native build passed. [Release](https://github.com/Per5on/spestoslav/releases/tag/android-preview-005) · [Android run](https://github.com/Per5on/spestoslav/actions/runs/43859570901)

## Preview 004 · app 0.2.1

- Put catalogue controls and refresh on one row and added responsive button labels. Native verification passed and the APK was published. [Release](https://github.com/Per5on/spestoslav/releases/tag/android-preview-004)

## Preview 003 · app 0.2.0

- Retired Home and postal search, introduced the revised four tabs, six interface languages and saved text sizing, and updated the catalogue presentation. Native verification passed and the APK was published. [Release](https://github.com/Per5on/spestoslav/releases/tag/android-preview-003)

## Preview 002 · app 0.1.2

- Cleaned up dependencies and code, tightened basket and receipt behavior, and verified Android smoke. The APK was published. [Release](https://github.com/Per5on/spestoslav/releases/tag/android-preview-002)

## Preview 001 · app 0.1.1

- First preserved interactive snapshot and standalone Android APK. Added a searchable locality, saved basket and early barcode lookup. Native compilation and Android 10 smoke passed. [Snapshot](docs/references/preview-001.html) · [Android run](https://github.com/Per5on/spestoslav/actions/runs/43600409741)
