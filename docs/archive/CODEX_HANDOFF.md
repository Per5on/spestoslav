# Current continuation — Alpha.6 Preview 025

**Read first:** [Alpha.6 remediation status and consolidated task list](ALPHA_006_REMEDIATION_STATUS.md).
The active branch is `p3-a-remediation`; application/test source revision is
`9380630a652cf3dbb9a77ae60966e3213289ae28` (subsequent commits are documentation-only).
The app candidate is
`0.6.0-alpha.6`, sequence `025`.

The Preview007 and alpha2M handoff material below is historical evidence.
Do not resume its old branches, next-actions, build instructions or release gates
as current work. Preserve it for audit and numbered-artifact history.

---

## Latest verified artifact — Preview007

- App/runtime source `5a1abb0a76ecc41da4c46c00f49dc3c5e22778e0`; backend CI44149787804 and Android44149787807 passed. Final native log explicitly confirms decoded Food/Technology images and five fuel choices, ordered tabs, shared location, camera permission denial/preview, synthetic barcode-image decoding, language/About metadata. No fatal app exception asserted. This is not three complete release passes.
- [Download artifact ZIP](https://github.com/Per5on/spestoslav/actions/runs/44149787807/artifacts/14360295033). Signed test APK `spestovnik-preview-007.apk`,75567529bytes, SHA256 `36cf2c5bb17d9021bc0bf7edd0989907f9017218fc6ea9b646b235a50e9312ba`.
- Downloaded ZIP digest verified: `363266ab7a7125d1d1e91f5f04d8ec8193ede546854988eb063447236a527081`. Safely extracted to `/workspace/work/preview007-native-pass-03/`; embedded APK checksum matched; captured Android screenshot inspected. Prior attempts/artifacts preserved. Artifact expires17December2026; keep downloaded copy.
- Optional local browser live visual aid was blocked by this environment's Chromium trust store (`ERR_CERT_AUTHORITY_INVALID`); no TLS validation was disabled and this is not counted as a passing browser/live test. Python HTTPS asset checks and actual Android gallery tests passed. Existing mock browser checks remain separate evidence.
- No public release/tag or Google Play upload. Email intentionally disabled. Live-price/GTIN and successful real-account/private upload acceptance limitations below remain open.

## Current recheck checkpoint — 17 November 2026

Live evidence: API0.6, readiness,1000+1000 snapshots, five fuel labels, nine HTTPS images and credits passed. Sofia filtering returns46 grocery branches and zero technology/fuel branches; no fabricated local availability. Disabled feedback503; unauthenticated account/receipt access401; synthetic invalid sign-in401 (not successful account acceptance). Email intentionally excluded.

- Owner explicitly authorized the APK without an email provider; keep delivery disabled.
- App source `5a1abb0a76ecc41da4c46c00f49dc3c5e22778e0`: backend CI run44149787804 passed. Fresh Android run44149787807 is in progress; previous successful APK is retained.
- Native checks now require decoded sample images in both Food and Technology, plus all five fuel labels; these passed on Android10. Do not weaken assertions to mask deployment or image failures.
- Backend source `557d900819d5c7194f49402ac11e09b75f37010a`:100 PostgreSQL/OCR tests and both SQLAlchemy CI legs passed; merged via PR17 as `9ba223de25942d2c1e862b49a5ca93087f24d9c9`.
- Found/fixed raw SQL transport doubling percent signs in two isolated trial product names. Versioned renderer now uses named-parameter dialect; tests cover all1000 source identities and repeated transport preserving existing flags/barcodes/aliases/brands. Shared import used corrected SQL only.
- Actual shared sync is complete, repeatable, and contains no price or barcode inventions. Inventory PR15 remains separate.

## Latest owner instruction: rerun checks and build without email

Build authorized; email provider intentionally excluded from this preview and is NOT a build blocker. Keep FEEDBACK_DELIVERY_ENABLED=false. Preserve the provider adapter for later private setup; do not ask for keys now. Rerun and inspect actual tests/native artifacts, retain previous builds and report live data limitations. Source transport audit corrected two doubled-percent catalogue names on isolated validation only; versioned renderer/regressions now pass100PostgreSQL/OCR tests. API0.6readiness and catalogue sync must remain explicit; no live-price claims from metadata.

# Спестовник — ongoing project handoff

Updated: **29 November 2026 (Europe/Sofia)**. Project status: **ACTIVE**.

This is the continuing project. Read this checkpoint, `PROJECT_STATUS.md` and the newest `ACTIVITY_LOG.md` entry first; do not restart by rereading old conversations. Handoff files preserve continuity; they do not run a background coding process by themselves.

### Approved naming for the next APK

The owner approved `0.6.0-alpha.1` as the user-facing release name, `020` as the artifact sequence and `20` as Android's version code. The working tree applies the name and keeps the mixed Android package and both ARM ABIs independent of the label and branch. The workflow selects `spestovnik-0.6.0-alpha.1-arm64-v8a.apk` and `spestovnik-0.6.0-alpha.1-armeabi-v7a.apk`. Dry Android prebuild retained the application ID and signing certificate from build 019. Actual install-over verification requires the signed APK and an ARM phone. Packaging still requires explicit approval. [Owner decision](PROJECT_COMMUNICATION.md) · [Build 020 preflight](ACTIVITY_LOG.md#28-november-2026--build-020-preflight)

**Build 020 readiness.** The database-backed backend suite, local mobile suite, all seven browser suites, Android dry prebuild, Android JavaScript export, and workflow lint passed. The scheduled renewal on the merged retry fix passed. The combined fuel, catalogue thumbnail and barcode-reference routes still returned HTTP 404 and feedback remained unavailable. Complete the production rollout and run hosted checks on the exact candidate before requesting APK approval. [Build 020 preflight](ACTIVITY_LOG.md#28-november-2026--build-020-preflight)

**Feedback.** The production API reported `available: false` on 28 November. Isolated backend checks and authenticated STARTTLS delivery to a loopback receiver passed. Production delivery requires an enabled Brevo configuration with a verified sender, followed by a controlled inbox test. [Feedback setup](FEEDBACK_SETUP.md)

**Scheduled renewal follow-up.** The first post-merge scheduled run passed on `5d31b4e` at 00:35 Sofia time on 29 November. The publisher wrote one grocery and four technology offers, verified all five by source, price and timestamp, and passed both comparison checks. A later live read found all five and passed both comparisons. [Scheduled run](https://github.com/Per5on/spestoslav/actions/runs/46197289501) · [Verification record](ACTIVITY_LOG.md#29-november-2026--scheduled-renewal-passed)

### 28 November 2026 — alpha2M continuation checkpoint

**Signed Android build.** Build 019, app 0.5.12, package `bg.spestoslav.preview.hybrid`, passed on approved source `c86efb47bcc9e38af2059cfa70991e113d37d74d`. Both APKs passed signature, ABI, version and SHA-256 checks. The follow-up is in the local working tree on `fix/alpha2m-fuel-grocery-scan`, based on that commit. A replacement APK requires explicit approval. [Build run](https://github.com/Per5on/spestoslav/actions/runs/46054704600) · [ARM64 · 31,723,009 bytes](https://github.com/Per5on/spestoslav/actions/runs/46054704600/artifacts/15225414627) · [ARMv7 · 26,003,587 bytes](https://github.com/Per5on/spestoslav/actions/runs/46054704600/artifacts/15226930257)

**Candidate changes.** The tab order is „Горива“, „Храни“, „Техника“, „Сравни цените“. Product-first comparison opens from a catalogue card or saved list and shows each priced variant and model from eligible local chains. Merchant names are slightly larger and use consistent colors in light and dark modes. Grocery comparisons show package prices and comparable unit prices. Dated startup prices appear before refresh, and current quotes take priority. Re-export the grocery and technology pack with `python scripts/export_startup_prices.py` when preparing an approved release. The barcode lookup uses the verified catalogue first and shows Open Food Facts matches as attributed references. [Changelog](../CHANGELOG.md#upcoming--alpha2m-follow-up)

**Thumbnail pack.** The candidate maps all 2,000 catalogue entries to representative product artwork by category and source product code. All 110 current WebP hashes match the versions stored in `spestovnik_thumbnails`. Recheck the public manifest and its versioned URLs after the backend route rolls out. [Thumbnail record](ACTIVITY_LOG.md#28-november-2026--catalogue-thumbnail-pack)

**Production readback at 14:19 Sofia time.** Readiness returned HTTP 200. The national feed served six grocery offers from two merchants, eleven technology offers from three merchants, and seventeen fuel offers from six chains for A95, diesel and LPG. The combined fuel route returned HTTP 404, so clients use the independent reads. The successful scheduled renewal on 27 November cleared the build 019 gate. The next observed scheduled run failed grocery API readback on a timeout. Direct publication restored coverage after earlier prices expired. The candidate renewal and retry changes await rollout. [Successful scheduled renewal](https://github.com/Per5on/spestoslav/actions/runs/46049263266) · [Overnight failure](https://github.com/Per5on/spestoslav/actions/runs/46100379800)

**Verification and next action.** Local checks passed for 164 PostgreSQL-backed tests, Ruff, strict TypeScript, mobile tests, browser suites and Android JavaScript export. Browser tests also passed barcode decoding and authenticated receipt upload with Bulgarian OCR using controlled inputs. Review the publisher rollout first, then verify a new scheduled run and both live comparisons through expiry. Expand eligible retailer coverage and validate Бензин 98+ and Дизел + once authorized Fuelo access is available. Complete the build 017/019 comparison on the same physical ARM phone, including camera, document scan, private receipt upload and startup timing. [Activity log](ACTIVITY_LOG.md#28-november-2026--handoff-reconciliation-and-release-checkpoint) · [Open tasks](PREVIEW_006_BACKLOG.md#28-november--alpha2m-fuel-grocery-and-scanning-follow-up) · [Fuelo API](https://developers.fuelo.net/) · [Fuelo terms](https://bg.fuelo.net/about/privacy?lang=bg)

### 27 November 2026 — alpha2M and the live price feed

The production publisher runs every four hours. The first live run served four grocery and six technology offers. The `alpha2M` source candidate uses build 019 and app 0.5.12. The additive grocery catalogue metadata went live before the signed ARM packaging. Measuring native scanner and startup performance still requires a same-device comparison. [Production refresh](https://github.com/Per5on/spestoslav/actions/runs/45964615435)

### 26 November 2026 — hybrid pricing recovery

Continue from the [current verification and coverage checkpoint](HYBRID_PREVIEW.md#26-november--pricing-and-approval-checkpoint). The live price feed is empty across all three categories. Real-source collection, controlled publication and replay passed, with partial grocery and technology coverage. The search and cache changes are in the local hybrid working tree. Source commit and APK approval are separate. Measure the Kotlin scanner against the existing Android path on the same device.

### 24 November 2026 — verified preview 10.9.1 Android APK

Delivered build 017 (app 0.5.10) from source `2726bce`. The package ID and signing certificate match preview 10.8.1, and Android version code advanced to 17. Hosted Android, browser and database checks passed. The two new live API routes still returned 404 at packaging. [APK artifact](https://github.com/Per5on/spestoslav/actions/runs/45425062806/artifacts/14936930787) · [Android build](https://github.com/Per5on/spestoslav/actions/runs/45425062806) · [Mobile checks](https://github.com/Per5on/spestoslav/actions/runs/45425040496) · [Backend checks](https://github.com/Per5on/spestoslav/actions/runs/45425040439)

### 24 November 2026 — preview 10.9.1 bug-fix plan

Use the [release plan](PREVIEW_006_BACKLOG.md#preview-1091-bug-fix-release-plan) and the new [mobile verification workflow](../.github/workflows/mobile-tests.yml). Run and assess the relevant checks before committing. The candidate implements the fuel and thumbnail fixes. Continue with hosted checks, backend rollout and the remaining release checks. [Candidate evidence](NEXT_PREVIEW_MOCK.md#preview-1091-fuel-and-thumbnail-checks)

### 24 November 2026 — next preview mock

Continue from the [mock report](NEXT_PREVIEW_MOCK.md) and [release TODO](PREVIEW_006_BACKLOG.md#next-preview-preparation). The mock covered all requested next-preview items. The next timing pass should separate app startup and first-price delivery in „Горива“ and correct the premature empty-price notice. Native receipt document capture and physical Android checks remain open. The next APK awaits explicit approval.

### 23 November 2026 — next beta

The [next commit and beta checklist](PREVIEW_006_BACKLOG.md#23-november-2026--next-commit-and-beta-checklist) combines the backend cleanup, submission expiry and receipt sweep with the new visual and live-data requirements. Start with the header preview and source evaluation. Obtain explicit APK approval after visual review, code review and backend dry tests.

### 21 November 2026 — Codex pre-alpha 010

Continue from Codex pre-alpha 009 `4ee0e90f7186452859db02c863e1a315a4d56905`. The [009 Android run](https://github.com/Per5on/spestoslav/actions/runs/44348096077) passed the native smoke, ARM APK and test-signed bundle jobs. GitHub lists all three 009 artifacts. Direct download from this environment returned HTTP 403, so package checksums and screenshots could not be independently rechecked. Owner requested a new internal 010 build using this baseline. The owner then paused build work. [010 run 44917016393](https://github.com/Per5on/spestoslav/actions/runs/44917016393) on `5f10369c06bfe95e2f2f65ceb458ae3b458c96ef` was cancelled. Wait for explicit owner authorization before dispatching another APK or AAB build. Carry forward the pending rollout acceptance below.

### 22 November 2026 — owner queue

**Preview 010.7 approved for internal ARM packaging.** The owner confirmed the existing 10.6 APK installs. The follow-up source has 8 pt padding above and below the 20 pt category icons, the approved fuel toolbar with Обнови at the far right and Дизел on the first row when it fits, and the market-scale logo in the header and Android launcher. Mobile tests, TypeScript, Expo dependency and prebuild checks, browser toolbar and directory checks, and inventory validation passed. Live directory rollout and installation of the follow-up APK are pending. The location field uses a narrower inset and a pale green highlight. [Candidate preview](references/candidate-location-preview.png).

Preview 010.7 uses app version 0.5.6, Android version code 13 and artifact sequence 013. The source review removed two superseded runtime logo assets. The owner-confirmed installable 10.6 baseline remains in Git and its original workflow.

The [Preview 010.7 Android run](https://github.com/Per5on/spestoslav/actions/runs/45062475962) passed at `ebc6ec0`. The signed ARM APK and test-signed AAB are available as workflow artifacts. Next action is physical-device installation and acceptance.

**Alpha Preview 10.6.** The owner authorized the internal ARM build after verification and requested a visual preview of the confirmed changes. App version 0.5.5, Android version code 12, package sequence 012. [Browser preview](references/alpha-preview10.6.jpg). It uses simulated data for the price comparison. Live directory rollout and physical-device acceptance remain pending.

The [ARM build](https://github.com/Per5on/spestoslav/actions/runs/45039195640) started from commit `11b6a3b33f003089439912911d437e05b29f90a6`.

See the [22 November TODO](PREVIEW_006_BACKLOG.md#22-november-2026--owner-todo) for the ARM-only workflow, compact header and tabs, Settings columns, thumbnail identity, two fuel rows and browser preview. After final beta acceptance and before the first release, write a short introduction to Спестовник covering the features verified at that point and what users can do with them.

**22 November fuel directory.** Added 722 stations to the seed and the saved „Търговски обекти → Горива“ directory. Two previously recorded EKO stations were matched to the Fuelo listings and kept with their official source. The saved directory now contains 724 stations and 1,563 locations across all categories.

| Chain | Stations on Fuelo | Stations in the saved directory |
| --- | ---: | ---: |
| [Rompetrol](https://bg.fuelo.net/brand/id/4?lang=bg) | 57 | 53 |
| [Lukoil](https://bg.fuelo.net/brand/id/2?lang=bg) | 219 | 204 |
| [Petrol](https://bg.fuelo.net/brand/id/6?lang=bg) | 209 | 194 |
| [Shell](https://bg.fuelo.net/brand/id/5?lang=bg) | 113 | 99 |
| [EKO](https://bg.fuelo.net/brand/id/1?lang=bg) | 102 | 97 |
| [OMV](https://bg.fuelo.net/brand/id/3?lang=bg) | 94 | 77 |

Fuelo is a third-party station directory. New seed rows carry the individual listing URL, map coordinates and check date. Same-name localities were resolved when coordinates clearly distinguished them. Seventy listings were left out where canonical locality assignment remained uncertain, mainly for motorway and resort addresses. This update covers branch locations. The live API rollout and data import remain pending.

**22 November technology directory and tab icons.** The category icons are now 20 pt above their labels, with 10 pt of padding on each vertical edge. The owner requested this revision without a visual preview. The browser screenshots below show the earlier 16 pt icons.

The inventory seed and the saved „Търговски обекти → Техника“ directory contain 174 physical locations from the seven requested retailers. The full saved directory contains 841 addresses. Each technology row records its source URL and canonical locality.

| Retailer | Physical locations | Official source |
| --- | ---: | --- |
| Techmart | 14 | [All 14 branch links in the product-page footer](https://techmart.bg/product/product/landing/511565) |
| Зора | 47 | [National locator](https://zora.bg/page/magazini-zora) and official city pages |
| JAR Computers | 15 | [Store map](https://www.jarcomputers.com/stores), including its listed partners |
| Техномаркет | 50 | [Locator and individual branch pages](https://www.technomarket.bg/magazini) |
| Ardes | 6 | [Shop addresses](https://ardes.bg/magazini-i-servizi) |
| Технополис | 36 | [Store locator](https://www.technopolis.bg/bg/stores) |
| Вали | 6 | [Public-facing sales locations](https://www.vali.bg/kontakti) |

The Вали service-only address and the Шереметя logistics centre were excluded from the store list. The live directory rollout still requires the API route and a separate data import. Android packaging remains at the owner approval gate.

**22 November grocery directory and 10 pt visual preview.** Category tabs keep their original icons above the labels, with 10 pt of padding on each vertical edge. Browser captures show [the open ⋮ menu](references/preview-10.5-menu-10pt.png) and [the unobstructed category tabs](references/preview-10.5-food-10pt.png).

The seed and the app’s dated fallback now contain 669 physical branches, including 571 from the six requested grocery chains. Other chains’ rows were preserved. The deployed directory still requires its API route and a separate data import.

| Chain | Addresses | Official source |
| --- | ---: | --- |
| Kaufland | 71 | [Contact page and its branch locator](https://www.kaufland.bg/moyat-kaufland/uslugi/kontakt.html) |
| Lidl | 147 | [National store index and store detail listings](https://www.lidl.bg/s/bg-BG/magazini/) |
| BILLA | 175 | [Map listing](https://www.billa.bg/magazini) |
| Fantastico | 48 | [Store pages](https://www.fantastico.bg/shops) |
| T MARKET | 119 | [Official store pages in the sitemap](https://tmarket.bg/sitemap/page/1.xml) and [closure and replacement notice](https://tmarket.bg/article/vajna-informaciya-za-klientite-ni-v-grad-sofiya-i-grad-burgas) |
| METRO | 11 | [Store pages](https://www.metro.bg/magazini) |

T MARKET coverage is partial. The map endpoint was unavailable in this check. Four announced closures and pages with ambiguous or incomplete addresses were excluded. Lidl and Fantastico listings marked as future openings were excluded. See the seed for individual source URLs. Android packaging remains on hold.

Verification passed for inventory identity and locality validation, mobile unit tests and TypeScript, and browser checks for the menu, six-language tab geometry, and directory recovery after a simulated 404.

**4 pt tab padding visual preview.** Set the top and bottom tab padding to 4 pt and kept the stacked icons and labels. Mobile unit tests, TypeScript, web export and the six-language browser toolbar check passed. The owner clarified that preview meant browser screenshots. Cancellation was requested for the mistakenly dispatched Android run 45035896667. Android packaging remains on hold. [Browser evidence](references/preview-10.5-icon-tabs.jpg).

**Category tab revision.** The owner rejected the label-only preview. The original four icons are restored above their labels at 16 pt with 1.5 pt vertical edge padding. Mobile unit tests, TypeScript, web export and the responsive browser toolbar check passed. The browser verifies both attributes and icon-above-label alignment. [Corrected screenshot](references/preview-10.5-icon-tabs.jpg). Android build approval remains pending for the revised SHA.

**22 November candidate.** Applied the compact header, location above the tabs, label-height tabs with 1.5 pt vertical padding, two Settings columns, and two static fuel rows. Transparent symbols are used where matched references are unavailable. Tomatoes have their own artwork and banana photos are scoped to banana catalogue codes. [Browser preview](references/preview-10.5-compact-layout.jpg).

The Android workflow now packages ARM64 and ARMv7 only and retains APK signature, ABI, and test-signed AAB checks. The x86_64 emulator job and artifact were removed at owner request. Installed smoke and live acceptance require an ARM Android device and remain pending. Both PostgreSQL matrix legs (117 tests each), mobile tests, TypeScript, Android config introspection and workflow shell syntax passed. Six fixture-browser suites passed, including narrow six-language controls and the tomato artwork check. No new package was built. Await acknowledgment of the revised exact SHA.

**Preview 10.5 candidate, awaiting exact-commit approval.** Candidate branch `codex/preview-10.5`, app version 0.5.4 and Android version code 11. The label and future artifact names use 10.5. The successful pre-alpha 010 artifacts below remain the rollback baseline.

- Implemented itemized merchant cards using price, quantity and subtotal from the same server quote. The cheapest complete basket opens first. Incomplete quotes identify missing prices, and timestamps distinguish comparison time from per-price verification where recorded. Older deployed API responses still display totals. [Fixture-based app preview](references/preview-10.5-comparison.png).
- Food and Technology use label-sized group buttons and the same anchored pop-up interaction for ⋯. Kept palettes 1, 6, 9, 11, 12, 13, 15 and 16. Existing saved palette IDs remain stable and removed selections resolve to default.
- Added four licensed, bundled 160 × 140 WebPs linked to six Burlex produce records and one Techmart Galaxy A17 5G record. They are representative photographs. [Source and license register](../mobile/assets/produce/SOURCES.md). Other catalogue entries use the existing fallbacks where a usable, matched photograph is unavailable. Wider product-image collection and live delivery are pending.
- Verification passed: PostgreSQL 16 on both SQLAlchemy versions, 117 tests each, inventory validation, npm tests, strict TypeScript, Expo dependency check, six Chromium suites, Android config introspection and smoke-script syntax. Browser tests used an isolated fixture API. No Android 10.5 packaging or installed smoke has run.
- Live read-only probes returned 200 for health, readiness and both catalogue snapshots. Each snapshot returned 1,000 products with zero deployed image links. Merchant directory and thumbnail endpoints returned 404. Live integration and physical device acceptance remain pending.

**Final 10.5 visual and catalogue identity pass.** Food and Technology thumbnails share a centered, contained white frame modeled on the milk, oil and sugar samples. Food symbols were re-rendered on white and remain bundled. Matched photos retain their provenance and other entries use symbolic fallbacks. Duplicate names are distinguished by unique source details such as brand/pack size, barcode, or catalogue code. The two banana rows use 81590 and 88590 because the catalogue describes both as bananas. The same distinction is available in search, basket and comparison. [Browser preview](references/preview-10.5-thumbnail-style.jpg).

Repeated checks passed: 117 PostgreSQL tests per SQLAlchemy leg, six Chromium suites, unit tests, strict TypeScript, Expo dependency compatibility, Android config introspection and native smoke syntax. The catalogue browser suite confirmed both duplicate banana labels, direct lookup by code, and the licensed Food and Technology thumbnails. APK/AAB dispatch awaits exact-SHA approval. Live acceptance and broader exact-photo coverage remain open.

**10.5 regression follow-up.** The currently deployed merchant-directory route returns HTTP 404. In that case the app shows a dated local snapshot of 116 branch addresses sourced from the repo's official-locator seed and continues to prefer the live route when present. The snapshot is labeled with its last source-check date, 14 November 2026. Photos open in a fit-to-screen in-app viewer with Close and Android Back. Food and Technology use actual representative group photos where the exact product lacks a usable photo. [Browser evidence](references/preview-10.5-directory-and-photo.jpg).

Rechecked 117 PostgreSQL tests per SQLAlchemy version, inventory validation, mobile tests, strict TypeScript, six Chromium suites, Android configuration introspection and Android smoke-script syntax. Browser coverage includes forcing HTTP 404, rendering a seed address, refreshing to live fixture data, and opening and closing the image viewer. The Android smoke script now includes photo viewer and Back checks. The candidate has yet to run on native Android. Wait for the revised commit's approval before packaging.

**Photo notice follow-up.** The owner approved `41296ea` and requested an explicit illustrative-photo notice. The updated candidate shows the notice in Food, Technology and the enlarged photo viewer in all six interface languages. Mobile tests, TypeScript, web export and the catalogue browser regression passed. [Browser evidence](references/preview-10.5-photo-notice.jpg). Await acknowledgment of the updated exact SHA for Android dispatch.

**10.5 Android runner follow-up.** [Run 44930361440](https://github.com/Per5on/spestoslav/actions/runs/44930361440) on approved `46a9640` had three separate blockers. Attempt 1 stopped resolving Gson 2.9.1. Attempt 2 compiled and verified the x86_64 APK, then the emulator stayed offline in ADB. Attempt 3 again compiled and verified the APK, then sdkmanager rejected the Android 10 Play Store image archive before emulator launch. No attempt installed the app. The revised workflow retries SDK installation up to three times and allows one clean AVD restart with a fresh ADB server. It keeps per-attempt emulator logs. YAML/Bash syntax and simulated recovery and permanent-failure paths passed. The app and smoke assertions are unchanged. Obtain exact SHA approval before dispatching the revised workflow.

**Build successful. Live testing pending.** The approved [Android run 44923545071](https://github.com/Per5on/spestoslav/actions/runs/44923545071) passed on `2d19a0c984215cd052e6e7ad341c5aa938605592`. GitHub reports successful installed Android 10 emulator smoke, ARM APK signature and ABI checks, and test-signed AAB validation. Artifacts: [ARM APK and native evidence](https://github.com/Per5on/spestoslav/actions/runs/44923545071/artifacts/14714899066), [test-signed AAB](https://github.com/Per5on/spestoslav/actions/runs/44923545071/artifacts/14714969060), [x86_64 emulator APK](https://github.com/Per5on/spestoslav/actions/runs/44923545071/artifacts/14715152373). Physical-device and live API/data acceptance remain pending. Preserve the built SHA and artifacts. Future builds require approval of the exact candidate.

**Next implementation and verification**

1. **Product WebPs for Храни and Техника.** Inventory missing and symbolic thumbnails. Pilot a batch matched by verified GTIN, manufacturer model, or source catalogue code. Prefer images of the correct variant and packaging from manufacturers or retailers with documented reuse rights. Use the existing 160 × 140 WebP canvas, preserve aspect ratio, and check compressed size and readability. Serve versioned images over controlled HTTPS with the existing on-device cache. Keep bundled symbolic fallbacks for unmatched, unavailable, or unlicensed images. Verify mapping, decode, offline fallback, and cache and size impact.
2. **Itemized Сравни цените.** Extend the basket response with each selected product, quantity, current verified price per package, subtotal, and verification timestamp for each merchant branch. Derive item prices and totals from the same server quote. Keep locality and offer scope, handle missing/expired prices explicitly, and rank only complete baskets. Check quantities, rounding, expiry, ties, branch isolation, all six languages, narrow layouts, and real-price coverage where available.

**Owner-approved layout.** Use expandable merchant cards. Each header shows the merchant, branch address, and basket total. Open the cheapest complete basket by default. Inside each card show product, quantity, price per package and line subtotal, with verification times in the details. Show comparison time above the cards. An incomplete basket displays “Липсват цени” and identifies missing items. Example with simulated prices:

| Product | Qty | A per pack | A subtotal | B per pack | B subtotal |
|---|---:|---:|---:|---:|---:|
| Milk | 2 | €1.25 | €2.50 | €1.10 | €2.20 |
| Oil | 1 | €3.00 | €3.00 | €4.00 | €4.00 |
| Sugar | 1 | €2.00 | €2.00 | €1.50 | €1.50 |
| **Basket total** | | | **€7.50** | | **€7.70** |

On mobile, each card shows its own price columns so the list fits narrow screens.

The owner accepted the merchant-card proposal. [Browser-rendered design sample](references/itemized-comparison-preview.png) uses simulated prices. The [TODO](PREVIEW_006_BACKLOG.md) also records content-width buttons for Храни and pop-up ⋯ menus in both catalogue tabs.

**Android runner correction.** [Run 44922323093](https://github.com/Per5on/spestoslav/actions/runs/44922323093/job/136900833868) on `69021ff` built and verified the x86_64 APK. The emulator runner got exit 255 from the unlock command immediately after boot, before installing the app. The corrected workflow provisions the same Android 10 Play Store AVD, verifies that the emulator can locate it, and waits for the input service before attempting unlock. It retries startup failures within a five-minute window and retains the emulator log. The smoke script and app source are identical to the prior approved candidate. YAML and Bash syntax checks passed. A local stub check verified recovery from exit 255 and that a crashing emulator fails before APK installation. Android CI has yet to exercise the correction. Wait for owner acknowledgment of this workflow revision before dispatch.

**Theme and thumbnail revision.** [Previous Android run](https://github.com/Per5on/spestoslav/actions/runs/44918974371) on `17a0750` compiled and verified the x86_64 APK. It stopped at the smoke assertion for Тъмен режим after opening Облик. ARM packaging was skipped. The revised candidate renames the setting to Тема, removes both image visibility controls, ignores legacy hide preferences, and places Dark mode above the palette grid. Grocery fallback WebPs add 7,808 source bytes to the existing app asset pack. Bundled defaults work without a manifest fetch, and remote grocery photos use the existing cache. The backend thumbnail API remains available for older clients. No storage provisioning or rollout was needed.

The revision repeated both PostgreSQL 16 test legs (117 passing each), mobile and strict TypeScript checks, six fixture-based Chromium suites, Expo native config introspection and the smoke script syntax check. Browser regressions verify legacy hide preferences no longer suppress thumbnails and that Dark mode and all 17 palettes remain reachable. [Updated dry-run captures](references/pre-alpha-010-dry-run.jpg). Wait for owner acknowledgment of the revised commit before another Android workflow dispatch.

**Candidate ready for review.** Implemented the [010 TODO](PREVIEW_006_BACKLOG.md) directly on the Codex lane. The additive read-only merchant API groups active recorded branches by category and locality without changing the existing store contract. The app adds the merchant directory and updates the compare tab, both catalogue toolbars, two-row groups and overflow, Technology illustrations, compact fuel selector, and nine distinct palette pairs. Added no runtime packages. Removed obsolete toolbar states, labels and unused category-level retailer requests outside the fuel overview. Reviewed package usages, Expo config plugins and the resolved dependency tree. No remaining dependency was shown to be unused.

| Pre-build check | Result |
|---|---|
| Backend and data | Local PostgreSQL 16 matrix passed 117 tests on each of SQLAlchemy 2.0 and 2.1, including Bulgarian OCR and merchant paging. Inventory validation found 116 seed rows with zero duplicates or unmatched localities. |
| Frontend and integrated dry run | Mobile tests, strict TypeScript including unused-code checks, Expo dependency compatibility and web export passed. Six Chromium suites passed with a loopback fixture API: toolbar and appearance, catalogue and merchant directory, menu, legal, network, and end-to-end basket/barcode/receipt flows. The toolbar was exercised in six languages at 320 px and 130% app font size. Local synthetic camera/photo and receipt inputs were used. [Screenshots](references/pre-alpha-010-dry-run.jpg) |
| Android preflight | Expo native configuration introspection and smoke script syntax passed for Спестовник 10, app 0.5.3 / versionCode 10, camera-only permission. APK/AAB packaging and installed Android acceptance await owner approval of the exact commit. |

The directory API was exercised locally. Deploying the API and verifying real merchant records, managed account, private storage, thumbnails, and feedback remain rollout work. Build permission must be tied to the reviewed commit SHA. Keep earlier artifacts.

### 18 November 2026 — concise daily handoff and Pre-alpha 009 status

| Area | Completed today |
|---|---|
| Preview008 recovery and release guard | Reconciled the uploaded review patch and draft PR #19, diagnosed why earlier Android jobs skipped, and removed the publication job. Preserved Preview007 and its numbered APK. |
| Backend and app corrections | Corrected locality ranking and literal wildcard handling, PostgreSQL receipt deletion order, identity deletion confirmation, duplicate-registration and typed auth errors, cold-start recovery, failed sign-out, accepted receipt upload feedback, camera and barcode notices, receipt submission state, and retry response disposal. The later locality change sorts prefix matches first and both groups alphabetically. |
| Visual changes | Implemented one shared locality text field with no dropdown control, rounded light-green Settings buttons, no Refresh border or focus outline, and an About screen ending at Feedback. Sample credits moved to the catalogue. Inspected native screenshots after correcting the initial visual interpretation. |
| Performance and packaging | Isolated menu state, indexed prices, kept scoped catalogue results visible during refresh, and parallelized stores and prices. Browser median menu-open time at 4× CPU throttle fell from 63.1 to 21.0 ms. Split emulator x86_64 from the phone APK, applied R8 and resource shrinking, and used a smaller header asset. Cancelled the requested run, restarted with the corrections, and fixed JNI cleanup by regenerating the ARM project. Verified Android 10 smoke on x86_64 and a signed 43,321,725-byte ARM APK on [run 44309388382](https://github.com/Per5on/spestoslav/actions/runs/44309388382), 42.7% smaller than Preview007. |
| AAB audit | Verified APK checksums, ABI contents and ARM64 16 KiB alignment. Identified unused demo strings, a test-only price wrapper, old workflow notices and a divergent local build command. A Play bundle needs its own release settings, upload signing and internal-track verification. |
| Pre-alpha 009 images and appearance | Prepared local `codex/pre-alpha-009` from verified Preview008 `b4b11ba`, version 0.5.2 and Android version code 9. Verified all nine bundled sample images, enabled them by default and preserved opt-out. Added «Облик», eight palettes and persistent dark mode. Verified source, catalogue links, dimensions and API delivery of 14 MIT-licensed 160×140 symbols before app integration. Seeded and checked the distinct Neon database `spestovnik_thumbnails`. |
| Profile data and feedback | Traced passwords to managed Neon Auth and verified the device only persists its session credential in Expo SecureStore. Exercised the feedback form and API through authenticated local STARTTLS. Confirmed Brevo HTTPS uses a verified From address, per-user Reply-To and fixed recipient `ivo77@duck.com`. No associated website or external deletion link exists. |
| «Изтрий данни» | Added a separate Settings action and confirmation. Guests can clear their saved list, location, preferences and app-stored credentials and temporary picker files without network access. Signed-in users also request deletion of private server data and receipt storage with the session checked against the authenticated owner. The sign-in account stays available. The UI reports server deletion separately. Already-forwarded feedback is handled through the documented contact. |

**Pre-alpha 009 verification and build.** The owner authorized internal APKs and AAB preparation. The final local pass returned 116 backend tests on each SQLAlchemy family and 19 targeted account and locality cases on PostgreSQL. Symbolic thumbnail linkage, dimensions, bytes, API cache versioning and seed replay passed. TypeScript, npm, Expo compatibility, browser catalogue/menu/toolbar/network/receipt/legal suites, appearance, and the three data reset paths passed. Android Hermes export and ARM64 prebuild passed. The Android workflow exercises the installed x86_64 APK, verifies both APK signatures and ABIs, and prepares an ARM AAB for bundletool validation with the Android debug certificate.

**Resume point.** Inspect the exact-head Android run and retain checksums and native visual evidence for the new numbered artifacts. The live API still lacks the candidate account and thumbnail routes and reports feedback unavailable. On rollout verify data erasure with a throwaway account, confirm server log, backup and delivered-feedback retention, and wire the thumbnail connection and verified Brevo sender and key on Render. Physical ARM responsiveness and Play upload signing are separate checks.

## Latest checkpoints (newest first)


### Pre-alpha appearance and symbolic thumbnails — 18 November 2026

- Registration forwards credentials to managed Neon Auth. The account and password hash live with the identity provider. The native app persists the provider session in Expo SecureStore and keeps short-lived access tokens in memory. Browser sessions stay in memory. The app never persists the password. Colour, dark mode, image preferences and basket data use ordinary local storage. Brevo and database credentials belong in server-side Render configuration.
- Rasterized 14 MIT-licensed Ionicons glyphs to 160×140 WebP files for the three catalogue categories and 11 product groups. Verified source/license, group linkage, dimensions, binary digests, API responses and repeatable seeding on local PostgreSQL before implementing app controls. Created separate Neon database `spestovnik_thumbnails` on the shared preview branch and verified all 14 digests and 13,600 bytes. No account or price data is stored there.
- The candidate exposes a versioned public manifest and images. Wire `THUMBNAILS_DATABASE_URL` privately in Render when deploying the backend. Live application-to-Neon traffic is pending. The mobile uses confirmed product photo links first, then linked group symbols and category symbols, which carry a symbolic-image label for accessibility. Bundled sample images stay available offline.
- «Настройки → Облик» has a default-on Images switch, eight palette choices, and a dark-mode switch. The catalogue switch uses the same preference. Browser integration verified image decoding and linkage, all eight palette choices, dark mode, opt-out, and persistence across reload. The full backend suite passed 114 tests, including a two-user Brevo Reply-To regression.
- Feedback uses a verified Brevo From address, the current user's email as Reply-To, and fixed recipient `ivo77@duck.com`. The live availability endpoint still reports disabled. Live sending needs the verified sender and private Brevo key in Render. No APK build or deployment accompanied this change.



### Pre-alpha 009 candidate — 18 November 2026

- Local branch `codex/pre-alpha-009` is based on the verified Preview008 source `b4b11ba`. Candidate metadata is sequence 009, version 0.5.2. It includes the pending locality ordering change.
- All nine sample WebPs were extracted from the signed Preview008 APK, matched to source hashes and decoded. Preview008 starts with sample photos hidden. Pre-alpha shows the three grocery and six technology samples by default and remembers opt-out. Dedicated browser tests decoded all nine with the API blocked and verified opt-out after reload. Samples retain their labels, attribution and comparison exclusion. The public grocery and technology catalogues still have zero image links across 2,000 real records.
- The actual feedback form and API sent one synthetic message over authenticated STARTTLS to a loopback test mail receiver. Verified API 202, SMTP envelope recipient, Reply-To and message body. The broader browser tests, TypeScript, npm and 113 backend tests passed. The live API reported feedback delivery unavailable. Brevo HTTPS is the intended free Render route and still needs a verified sender and server-side key for a real inbox test.
- No APK build, production change, external email or push was made. Next action is a device check of the pre-alpha sample gallery on the next authorized build and a single live feedback send once the sender and key are available in Render.



### Locality search order and deletion access — 18 November 2026

- Pending backend change puts starts-with matches ahead of other contains matches and sorts both groups alphabetically by the displayed settlement name. Cyrillic and Latin searches are covered. The existing app keeps the API order in its single search field. Local suite passed 113 tests, including nine locality tests exercised separately against PostgreSQL.
- The app has no associated website or web deletion link. The in-app deletion control is available to signed-in users. The web deletion requirement remains open for Play publishing. No production deploy or APK build accompanied this checkpoint.



### Verified Preview008 APK and AAB audit — 18 November 2026

- [Android run 44309388382](https://github.com/Per5on/spestoslav/actions/runs/44309388382) passed Android 10 emulator smoke, ARM packaging and APK signature/ABI checks at `b4b11baa1c679ae817bb5c73b72e46ad4bc7f17c`. [Artifact 14429854071](https://github.com/Per5on/spestoslav/actions/runs/44309388382/artifacts/14429854071) contains the APK and native evidence. Independently checked the artifact ZIP digest and APK SHA-256 `34b2d4334b19a0d2792b390b5293d3f17c721fa0fe05a26e31ff1d68664fda83` and both ARM ABIs. APK 43,321,725 bytes, down 32,245,804 bytes (42.7%) from Preview007. Reinspected native screenshots.
- Archive comparison: 19,517,112 bytes less from x86_64 exclusion. Packed DEX went from 20,232,248 to 8,533,376 bytes. Packed ARM native payload is 30,434,788 bytes across both ABIs. All ARM64 ELF load alignments and all stored native ZIP offsets met 16 KiB in the inspected APK. Some 32-bit ELF segments use 4 KiB. Verify the eventual Play-generated ARM64 splits and run on a 16 KiB device.
- Rechecked TypeScript with unused locals/parameters enabled, mobile unit tests, mocked native thumbnail cache and 112 local PostgreSQL/OCR tests. Exact-head backend CI passed. Android smoke uses the x86_64 emulator APK. Physical ARM performance, real receipt/auth flows and Play install/upgrade remain open. Live API 0.6.0 does not yet expose `DELETE /api/v1/account`.
- Safe cleanup candidates: six obsolete `demoError` translations, old preview workflow notices in the current lane, and the test-only `lowestPrice` wrapper once its tests directly exercise the production pricing index. Retain server sample endpoints for Preview007 clients and keep web barcode dependencies for browser tests. Replace the divergent local preview build command with a shared preview configuration. Gate or defer the retailer request on Receipts and test corrupted native cache entry recovery.
- AAB next step is a separate release lane with the Play application ID, monotonic versionCode, upload-key signing and separate release inputs. Expo prebuild plus Gradle `bundleRelease` produces the bundle. Validate generated splits with bundletool, check download/installed sizes and test the AAB in Play internal testing after identity deletion and policy checks. Test Hermes bundle compression and launcher resource changes with cold-start baselines before adopting them. No app code, signing or publishing changes were made during this audit.



### Preview008 restarted on the corrected source — 18 November 2026

- Corrected candidate `2b511f09ab1667fee6d2a81715067bd8a0dce021` is on draft PR #19. [Backend CI](https://github.com/Per5on/spestoslav/actions/runs/44307055281) passed. [Android workflow](https://github.com/Per5on/spestoslav/actions/runs/44307049747) is the internal run to inspect.
- Repeated the browser responsiveness and offline sample checks on the corrected source. Median menu time at 4× CPU throttle was 21.0 ms, down from the 63.1 ms baseline. The p95 was 30.1 ms, down from 105.1 ms. All nine sample images decoded with API requests blocked. About contained no product links.
- Acceptance gates are native visual smoke evidence and verification of the signed ARM package size against the 75,567,529-byte Preview007 APK. The same-device ARM responsiveness comparison remains open.
- Android 10 smoke passed on run 44307049747. Its ARM package step failed during Gradle native clean because CMake referenced removed JNI codegen. [Retry 44309388382](https://github.com/Per5on/spestoslav/actions/runs/44309388382) at `b4b11ba` regenerates the Android project before compiling ARM. App source and smoke assertions are identical. Inspected the first run’s native screenshots for the single locality field, borderless Refresh, Settings and About.



### Preview008 stopped for visual corrections — 18 November 2026

- At the owner's request, [Android run 44306415234](https://github.com/Per5on/spestoslav/actions/runs/44306415234) on commit `687b467` was cancelled. GitHub reports no Preview008 APK artifact.
- Corrected two interpretation errors in the candidate. Refresh has no border in any state and shows keyboard focus through its background. About ends with Feedback and contains no product rows. Licensed sample image credits accompany the corresponding sample cards in the catalogue.
- Reviewed new browser screenshots and checked computed Refresh border and outline widths, Settings, About content, location input, catalogue and sample credits. TypeScript, npm and browser suites passed. Corrections remain local. Wait for the owner to restart Android CI with the corrected source.



### Preview008 candidate build commit — 18 November 2026

- Rechecked the two GitHub uploads and draft PR #19. Its prior head `daa73ae` had no Preview008 APK artifact. This candidate keeps sequence 008 and version 0.5.1 for the first internal APK.
- Phone package uses arm64-v8a and armeabi-v7a. Android 10 CI uses a separate internal x86_64 APK for the Play Services emulator. CI packages the phone APK after the smoke test and verifies its signature, native architectures and checksum. R8 and resource shrinking are enabled for both CI variants. There is no publication job.
- All four original visual requests passed browser verification. Refresh and buttons use green focus styling, Settings uses rounded light-green options, About displays readable image credits, and location search uses a single shared field and queries after two characters. Reviewed actual catalogue, Settings and About screenshots. Android CI captures the same screens separately for inspection.
- Local regression gates passed: 112 PostgreSQL/OCR tests on each SQLAlchemy family, TypeScript, npm, Expo compatibility and browser suites. Android 10 CI and measurement of the signed ARM package are separate gates. The requested mid-range physical ARM profile and real account deletion/receipt storage remain open.


### Preview008 optimization implementation and dry tests — 18 November 2026

- Applied local app changes on `codex/preview-008`: isolated overflow state and removed the modal fade, indexed prices by product and branch with expiration invalidation, skipped hidden search work, kept scoped catalogue data visible during refresh, and fetched stores and prices concurrently. Price applicability still depends on the visible locality's branches.
- Bundled all nine opt-in sample thumbnails and their credits. Replaced the runtime header with a 25,788-byte WebP and added 59,266 bytes of WebP samples. Compared with the prior 1,008,792-byte runtime header this is a net source-asset reduction of 923,738 bytes. Launcher icon and original artwork are preserved. Added bounded, URL-versioned native thumbnail caching for supported HTTPS images. Shared production catalogue still has zero assigned real photos and source reuse permission remains open.
- Same local Chromium setup, 16 opens per setting. Click to menu mount plus two animation frames at normal/4×/6× CPU throttle improved from medians of 36.1/63.1/91.1 ms to 21.0/22.2/31.3 ms. p95 went from 51.5/105.1/198.9 ms to 32.1/34.0/39.9 ms. A fresh browser context decoded all nine assets with app API requests blocked and showed About credits. TypeScript, unit checks, browser menu/layout/catalogue/network tests and mocked native thumbnail cache checks passed.
- Generated Android Hermes bundle and the Android 10 prebuild configurations for ARM64, x86_64 and ARM64 with R8/resource shrinking. Opt-in flags are `SPESTOVNIK_DRY_ANDROID_ABI=arm64-v8a` (or `x86_64`) and `SPESTOVNIK_DRY_ANDROID_SHRINK=1`. The default distribution configuration keeps its existing ABI support.
- Host is x86_64 and lacks Android emulator tooling and `/dev/kvm`. Available workspace storage was about 3.5 GB. The requested mid-range ARM, 8 GB RAM, 256 GB storage run and signed package-size measurements are pending. Use a matching device or an ARM-capable test host, repeat native menus, offline assets, cache and camera/receipt checks, and measure signed variants before changing default release packaging. No commit, push, deployment, or signed build.



### Preview008 performance, image and package investigation — 18 November 2026

- **Responsiveness.** Menu open is local. The overflow state lives in the top-level component, so opening it re-renders the catalogue, filters and groups up to 1,000 products, recreates the visible cards, and repeats per-card price/store scans. The native modal also fades. Local Chromium with a simulated catalogue, eight opens per setting, measured click to menu mount plus two animation frames at 33 ms median / 44 ms max at normal CPU and 67 ms / 91 ms at 4× throttle. These are browser smoke timings. Android frame profiling is pending. Separately, real catalogue snapshot reads returned 411 KB and 439 KB in 3.44 s and 3.12 s during the probe. A separate gzip probe transferred 42,850 and 55,131 bytes respectively. The app parses, validates and rewrites snapshots, resets visible data on some switches, and serializes stores then prices. Retried reads can extend loading during outages.
- **Recommended app work.** First isolate overflow state, memoize catalogue render inputs, and index eligible prices once per locality. Keep the last valid scoped snapshot visible while revalidating and fetch only data needed by the active screen. Measure before virtualizing the larger lists. Profile menu fade separately from the time to the first frame and to interaction readiness.
- **Images.** Shared Neon read-only counts and live catalogue snapshots agree on zero linked images for 1,000 groceries, 1,000 technology products and five fuel types (fuel count from Neon). The nine checked-in JPEGs belong to the server's opt-in sample catalogue. All nine public URLs returned HTTP 200 and fully decoded. A local browser decoded a sample with the API present and lost it when sample API requests were blocked. The mobile catalogue cache stores metadata and image URLs. The app has no guaranteed persistent thumbnail cache or bundled sample gallery.
- **Recommended image work.** Bundle only the existing approved sample gallery for offline first use, preserve sample labels and credits, and keep those records separate from offers. A scratch 240 px WebP conversion of the nine files reduced 256,833 bytes to 59,266 bytes. Visually check that conversion on device. Three Techmart product pages exposed image URLs and their source images decoded over HTTPS. The originals weighed about 0.90–1.14 MB each and reuse permission is unverified. For real products, pilot a small set of manufacturer or retailer images with exact product-code matching, documented reuse permission and source attribution. Store versioned, resized files under an owned HTTPS origin and cache them on device by content version, with a bounded disk budget and eviction. Fresh offline devices can show bundled samples. Real thumbnails become available offline after downloading. Missing or expired files keep a placeholder.
- **APK.** Downloaded and SHA-256 verified Preview007 before reading its APK ZIP directory. The signed universal APK was 75,567,529 bytes. Packaged native libraries by ABI used 18,103,152 bytes on arm64-v8a, 12,331,636 on armeabi-v7a and 19,517,112 on x86_64. DEX used 20,232,248 bytes. Removing both non-ARM64 library sets accounts for about 31.85 MB, implying about 43.72 MB before repackaging, signing and shrinking effects. A scratch header conversion from 1,008,792 bytes to 25,788 bytes shows a secondary saving. Preserve original icon and reference art.
- **Dry-test gate.** Before any real commit or release build, compare a clean baseline and isolated changes with the same Android 10 and ARM64 target configuration. Measure menu and Settings first frame/settled times, p50 and p95, frame overruns, and cold versus warm tab/load times. Exercise fresh offline samples, warm offline real thumbnails, failed image recovery, and price/store separation. Size trial sequence is universal baseline, same-source ARM64-only and x86_64-only packages, then R8 and resource shrinking, then derived header assets. Compare signed APK bytes, per-device AAB download and installed sizes separately. Recheck camera, image barcode decoding, receipt picker, localization and permissions with shrinking enabled. Keep x86_64 for emulator verification and 32-bit support if required. Review the Kotlin reference on the same ABI, signing and measurement basis before claiming a threefold comparison. No app/configuration change, commit, database write or build was made in this investigation.


### Preview008 recheck — 18 November 2026

- Active checkout: `/workspace/work/spestoslav`, `codex/preview-008`, based on `daa73ae` ([draft PR #19](https://github.com/Per5on/spestoslav/pull/19)). The committed head passed [backend CI](https://github.com/Per5on/spestoslav/actions/runs/44287192549). The [PR Android run](https://github.com/Per5on/spestoslav/actions/runs/44287192548) and [latest manual run](https://github.com/Per5on/spestoslav/actions/runs/44292063248) were skipped. The Android workflow auto-builds Preview007 PRs only and requires `confirm_build: true` on manual dispatch.
- Local backend changes prioritize exact and prefix locality names before substring matches, fix the foreign-key order for deleting receipt rows, require an explicit provider deletion confirmation, and map the provider's duplicate-registration response to HTTP 409. The deployed API still uses the earlier locality ranking. The live Neon Auth schema lists `/delete-user`; an authenticated real deletion has not been exercised.
- Local app changes replace the location dropdown with one shared input that searches after two characters, keep green focus styling in place of black button outlines, give Settings light-green rounded options, and present image credits as titles with links. Session restore offers a retry after an outage, sign-out retains the session when server revocation could not be confirmed, receipt upload distinguishes an accepted upload from follow-up read failures, and submission feedback belongs to the selected receipt. Reviewed the existing typed errors, image and permission notices, and retry body disposal.
- The local Android workflow is APK-only. No commits, pushes, deploys, APK builds, or publication were made during this recheck. Keep the review patch and this recheck separate from the verified Preview007 artifact below.
- Evidence: 112 backend tests passed locally on each SQLAlchemy family with disposable PostgreSQL 16 and Bulgarian OCR. The 16 targeted tests passed against PostgreSQL directly on both families. TypeScript, npm tests, Expo dependency checks, simulated Chromium workflows and public API read probes passed. Android prebuild in a scratch directory produced versionCode 8, versionName 0.5.1, and minSdk 29. Browser evidence is under `/workspace/work/spest-browser-*`; the direct account provider checks used mocks.
- Next gate: complete release-grade Android 10 checks on the final source and use an authorized throwaway account to verify real-provider deletion and private receipt storage. Account deletion during a concurrent upload and the retention/legal decisions in [ACCOUNT_DELETION.md](ACCOUNT_DELETION.md) remain open. Keep feedback delivery disabled.


### Review patch — 18 November 2026 (not yet built or verified in CI)

Applied on top of Preview007 source `5a1abb0`; **no sequence/version bump and no build was made** (sequences are immutable; a build needs a new sequence and the owner's confirmation). Details: [ACCOUNT_DELETION.md](ACCOUNT_DELETION.md) and the 18 November entry in [ACTIVITY_LOG.md](ACTIVITY_LOG.md).

- App: session restore warms the API and retries once after cold starts; typed `ApiError` and specific sign-in/sign-out/delete messages in six languages; receipt upload no longer reports failure after a successful upload; clearer camera-denied and no-barcode messages; retried 5xx bodies are cancelled.
- Backend: new `DELETE /api/v1/account` with tests (`tests/test_account_deletion.py`). Not run locally against PostgreSQL; the identity-provider `/delete-user` call is unverified against real Neon Auth.
- Tests: `test-cache.cjs` pins `esModuleInterop`; new `test-errors.cjs` is part of `npm test`.


### Latest verified artifact — Preview007

- App/runtime source `5a1abb0a76ecc41da4c46c00f49dc3c5e22778e0`; backend CI44149787804 and Android44149787807 passed. Final native log explicitly confirms decoded Food/Technology images and five fuel choices, ordered tabs, shared location, camera permission denial/preview, synthetic barcode-image decoding, language/About metadata. No fatal app exception asserted. This is not three complete release passes.
- [Download artifact ZIP](https://github.com/Per5on/spestoslav/actions/runs/44149787807/artifacts/14360295033). Signed test APK `spestovnik-preview-007.apk`,75567529bytes, SHA256 `36cf2c5bb17d9021bc0bf7edd0989907f9017218fc6ea9b646b235a50e9312ba`.
- Downloaded ZIP digest verified: `363266ab7a7125d1d1e91f5f04d8ec8193ede546854988eb063447236a527081`. Safely extracted to `/workspace/work/preview007-native-pass-03/`; embedded APK checksum matched; captured Android screenshot inspected. Prior attempts/artifacts preserved. Artifact expires17December2026; keep downloaded copy.
- Optional local browser live visual aid was blocked by this environment's Chromium trust store (`ERR_CERT_AUTHORITY_INVALID`); no TLS validation was disabled and this is not counted as a passing browser/live test. Python HTTPS asset checks and actual Android gallery tests passed. Existing mock browser checks remain separate evidence.
- No public release/tag or Google Play upload. Email intentionally disabled. Live-price/GTIN and successful real-account/private upload acceptance limitations below remain open.

### Current recheck checkpoint — 17 November 2026

Live evidence: API0.6, readiness,1000+1000 snapshots, five fuel labels, nine HTTPS images and credits passed. Sofia filtering returns46 grocery branches and zero technology/fuel branches; no fabricated local availability. Disabled feedback503; unauthenticated account/receipt access401; synthetic invalid sign-in401 (not successful account acceptance). Email intentionally excluded.

- Owner explicitly authorized the APK without an email provider; keep delivery disabled.
- App source `5a1abb0a76ecc41da4c46c00f49dc3c5e22778e0`: backend CI run44149787804 passed. Fresh Android run44149787807 is in progress; previous successful APK is retained.
- Native checks now require decoded sample images in both Food and Technology, plus all five fuel labels; these passed on Android10. Do not weaken assertions to mask deployment or image failures.
- Backend source `557d900819d5c7194f49402ac11e09b75f37010a`:100 PostgreSQL/OCR tests and both SQLAlchemy CI legs passed; merged via PR17 as `9ba223de25942d2c1e862b49a5ca93087f24d9c9`.
- Found/fixed raw SQL transport doubling percent signs in two isolated trial product names. Versioned renderer now uses named-parameter dialect; tests cover all1000 source identities and repeated transport preserving existing flags/barcodes/aliases/brands. Shared import used corrected SQL only.
- Actual shared sync is complete, repeatable, and contains no price or barcode inventions. Inventory PR15 remains separate.

### Latest owner instruction: rerun checks and build without email

Build authorized; email provider intentionally excluded from this preview and is NOT a build blocker. Keep FEEDBACK_DELIVERY_ENABLED=false. Preserve the provider adapter for later private setup; do not ask for keys now. Rerun and inspect actual tests/native artifacts, retain previous builds and report live data limitations. Source transport audit corrected two doubled-percent catalogue names on isolated validation only; versioned renderer/regressions now pass100PostgreSQL/OCR tests. API0.6readiness and catalogue sync must remain explicit; no live-price claims from metadata.


## Current outcome and authorization

- The owner **authorized committing and building Preview007**, with real functionality and connections. Do not ask for the same build permission again. Do not describe mocks, metadata or green CI as proof of complete live readiness.
- **Preview007 APK built, signed and passed Android 10 smoke tests.** It is an internal test artifact, not a published release and not yet a fully live acceptance result.
- The connected API serves **0.6.0** after backend PR #17 merged as `9ba223de25942d2c1e862b49a5ca93087f24d9c9`; Render deployment `dep-dbua0l6k1f9s739t83d0` is live and `/ready` succeeds.
- The owner chose **free HTTPS email delivery**. Brevo adapter implemented; owner explicitly answered **“Not yet”** to account/sender verification and private API-key setup. Email delivery must stay unavailable until those steps and a real delivery test complete. No paid upgrade is authorized.
- Shared Neon catalogue sync completed in one guarded transaction and was replayed unchanged: 1000 groceries, 1000 technology products, five fuel labels; 139 stores / one inactive and zero current prices. Original grocery/store hashes preserved. Recovery `br-ancient-wildflower-bambdbd4` retained. PR #15 five-store inventory import remains unapplied.
- Preserve published Preview005 and all previous APKs/reference images. Preview006 work remains separate. Google Play testing follows Preview007 and has additional release/privacy/signing gates.

## Branches, worktrees and PRs

| Lane | Worktree / branch | Current evidence |
|---|---|---|
| Android/app | `/workspace/work/spestoslav-preview007`, `codex/preview-007` | [PR #16](https://github.com/Per5on/spestoslav/pull/16), app commit `5a1abb0a76ecc41da4c46c00f49dc3c5e22778e0`; backend CI44149787804 passed, Android44149787807 passed. Previous48c7442 native pass retained. |
| Backend rollout | `/workspace/work/spestoslav-preview007-api`, `codex/preview-007-live-api` | [PR #17](https://github.com/Per5on/spestoslav/pull/17). Head `557d900819d5c7194f49402ac11e09b75f37010a` passed100 tests and both SQLAlchemy CI legs44121768070; PR merged as9ba223de, deployed live. |
| Grocery store inventory | `/workspace/work/spestoslav-inventory`, `inventory/reconcile-pr2-pr12-20261117` | [PR #15](https://github.com/Per5on/spestoslav/pull/15), `15ea1f61e4b4f8ab86d0cb89d6a5b6b3063fdb7b`, exact-head CI passed. No shared import. |
| Older preserved checkout | `/workspace/work/spestoslav` | Older005 source and local assessment notes. Use the active worktrees above; do not reset/delete this checkout or its edits. |

Main was `39304dc` when the rollout branch was prepared. Check current refs/working trees before editing. PR #15 inventory and PR #16 app must not overwrite the newer HTTPS feedback implementation when branches are later reconciled.

## Confirmed design and product decisions

- Keep Expo54 / React Native / TypeScript and FastAPI / Python / Neon PostgreSQL / Render. No Flutter or architecture rewrite.
- Green header, orange selections; golden money-bag/coins logo. Piggy-bank artwork and old previews remain archived, not active branding.
- Four upper tabs: **Храни, Техника, Горива, Моят списък**. No Home category or lower ribbon. Location search is by settlement only; no postcode UI/storage or invented GPS/radius/directions.
- Three-dot menu with scan, login, receipts, Settings and About; Feedback is inside About. Font/language/Terms/Privacy are in Settings.
- Six interface languages: Bulgarian, English, German, Spanish, French and Russian. Actual app text increases by1logical point at every saved size setting. Legal text currently has BG/EN versions with an explicit fallback in the other interface languages.
- Photos are illustrative examples and need not depict the exact product. Keep attribution and clear labels; never convert an illustration into a verified SKU/price claim.
- No CAPTCHA or CAPTCHA verification. Feedback recipient is fixed server-side to **ivo77@duck.com**. Credentials stay out of chat, source, APK and logs.
- Developer: **Ivaylo Yovchev**. Legal framework: **EU**. Do not invent a specific member state or postal address. Operator/contact/retention/provider details still need finalization before public testing.

## Complete task checklist and current results

| Task | Result / status |
|---|---|
| Remove Home and postal functionality | Already retired through0006; do not rerun retirement SQL. Empty deprecated `postal_codes` response field remains only for older-client compatibility; no postal search/storage restored. |
| Four tabs, My List moved up, lower ribbon removed | Implemented and checked in browser/native navigation. “Техника” uses title case. |
| Narrow header/location/search controls | Header top padding15→10; compact shared settlement-only picker and search. Existing approved layout preserved. |
| Food/technology action rows | Stores precedes Products, then snug Refresh; first two controls share available width. Responsive labels and wrapping passed narrow320px/130% checks across six languages. |
| Fuel action row and five choices | Stations / Fuel / Refresh; five choices implemented. Underlying canonical grade metadata passed local tests and two isolated Neon imports; not yet imported into shared preview. No prices inferred. |
| Remove black Refresh outline | Done; thin green border/focus styling retained. Native screenshot inspected. |
| Larger thumbnails and cart feedback | Thumbnail component/failure fallback implemented; adding to list flashes green for one second. Sample galleries verified in browser and all nine live HTTPS assets fetched successfully; enhanced native decoded-image checks passed in run44149787807. |
| Product search and selection | Typed-query-only apply, multi-selection, pending selections across queries and clear/category reset fixed; regression tests passed. |
| Actual font +1pt and button autosizing | Implemented for actual app text at every setting. Font/model tests and narrow layout checks passed. |
| Settings, languages, About, Feedback placement | Implemented; menu and persistence tests passed. Native language/version/About checks passed. |
| Grocery catalogue |1,000 source-backed Burlex identities, six approved groups, bounded metadata caching/pagination. Shared preview has these identities. This is not1,000 verified barcodes or current offers. |
| Technology catalogue |1,000 distinct Techmart codes/names, source URLs and five groups documented. Isolated Neon import repeated with identical product hashes; shared preview still has0technology products. |
| Required technology chains | Zora, Technopolis, Technomarket, Techmart, Vali, Ardes, JAR Computers documented. Existing shared directory has six of these; new Techmart directory insertion passed local and repeated isolated-Neon tests; shared Techmart identity inserted safely; no locations invented. Preserve other existing chains and inactive state. No synthetic branches imported. |
| Required fuel chains | Lukoil, Petrol, Shell, EKO, OMV, Rompetrol all exist in the shared directory; other existing chains retained. Physical coverage and verified prices remain partial/absent. |
| Five fuel records | Owner-approved Бензин95, Бензин98+, Дизел, Дизел+, Автогаз taxonomy added in `data/fuel/types.json` / `scripts/import_fuel_types.py`; four safety tests and two isolated-Neon imports passed. No shared import yet; no station/GTIN/price claims. |
| Sample image database |3original grocery references preserved plus6licensed Commons technology illustrations;9assets/credits/hashes checked. Sample mode defaults off. Server endpoint availability was saved after proving explicit opt-in, `is_demo=true`, `verified=false`, no price and comparison exclusion. Configuration saving is not deployment verification. |
| Barcode and camera | GTIN validation, manual/image/camera paths, unknown-code review and denied-permission fallback implemented. Native camera denial/preview and actual synthetic-image decode passed. Browser synthetic camera decode passed. Real GTIN coverage remains0; physical-phone testing still needed. |
| Receipts and OCR | Private upload, async I/O, idempotent request handling, Bulgarian OCR, item confirmation/moderation and owner deletion tested locally/mock. Actual managed-account/private-storage/worker flow after deployment still needs live evidence. |
| Comparison | Full-basket/unit-price/location isolation and missing-coverage behavior tested with synthetic data. Shared preview has0current prices; do not claim live cheapest-store coverage. |
| Free shop routing | Planned; synthetic4km matrix simulation tested. Real GPS/navigation/route service is not implemented. |
| Feedback transport | SMTP adapter tested, but Render Free blocks465/587. Owner chose Brevo HTTPS; adapter and failure/privacy tests passed. Sender/key setup not done; delivery explicitly disabled. Never claim inbox delivery from provider acceptance alone. |
| Terms and privacy | BG/EN draft generated from one app JSON source; Settings links, illustration clause and unsent feedback-draft preservation tested. Final operator/provider/retention/transfer/account-deletion details remain pre-Google-Play gates. |
| Native networking failure | First007build compiled/signed but location lookup failed after75s; screenshot showed catalogue/location network errors. Added bounded safe-read retries covering body timeouts, cancellation and transient502/503/504; writes never automatically replay. Failure-injection browser/unit tests passed; corrected Android run passed. No TLS bypass or weakened location assertion. |
| Code/CI cleanup | Empty schemas module removed, duplicate httpx dependency cleaned, imports/router inclusion organized, preview metadata centralized, generated diagnostics ignored and artifact upload uses warn. Keep intentional imports/web dependencies/Expo system UI/saved-list storage key. Do not remove used `comparison.cheapest`. Archive/changelog consolidation remains secondary pending work. |
| Optimization trial | Asset/ABI accounting and SDK flag validation done only. Derived header17,236bytes versus1,008,792original; non-ARM64 native bytes about31.85MB. ABI-separated signed builds, R8/resource shrinking and runtime measurements are NOT implemented/verified yet. |
| Pricing/push monetization | Core/free approach retained; paid notifications deferred. No payment/push rollout performed. |
| Final three-pass release gate | NOT complete. Individual backend/browser/native checks are evidenced; do not relabel them as three complete final-source/live passes. |
| Google Play test preparation | Pending after007: verified sources/links, real account/receipt/email/location checks, final privacy/account deletion, signing and release review. No publication performed. |

## Inventory reconciliation result — separate lane

- PR #15 merged current-main compatibility into its branch and resolved the retired postal-column conflict. Integrated seed:143rows,13current columns,9CBA,35uniquely matched locality triples, no normalized duplicates.
- Fresh shared baseline:139stores,139linked,138active. Row-level result: **138unchanged,5net-new candidates,1inactive Mini Mart retained outside seed**. Do not infer additions by143minus139.
- Mini Mart Hristo Botev75 is still absent from the current locator and present in the older page: pending/inactive, **not confirmed closed**. Current feed357raw records; IDs75/118 duplicate Patriarch Evtimiy61, retained once.
- Four officially closed T MARKET addresses are absent from the seed/preview. Seven suggested alternative stores are not seven proven one-to-one relocations. New Bansko address and relocated Teteven address verified; old Teteven address unspecified and not invented.
- Five candidates: T MARKET Bansko/Teteven and three CBA Bansko/Blagoevgrad addresses. Safeguarded local replay139+5→144total/143active on both schemas, every original row retained, second run unchanged. Shared import still pending.
- Evidence: [Issue #14](https://github.com/Per5on/spestoslav/issues/14), [PR #15](https://github.com/Per5on/spestoslav/pull/15), [exact-head CI](https://github.com/Per5on/spestoslav/actions/runs/44096315610), reconciliation document on that branch. Keep the importer’s explicit `legacy-preview` mode for this shared legacy schema.

## Exact verification and artifacts

| Evidence | Result |
|---|---|
| App source48c7442 backend CI | [44105274087](https://github.com/Per5on/spestoslav/actions/runs/44105274087), SQLAlchemy2.0/2.1 passed. |
| First native attempt3867e5e | [44098576002](https://github.com/Per5on/spestoslav/actions/runs/44098576002): APK compiled/signed; failed Sofia lookup. Retained for diagnosis. |
| Corrected native source48c7442 | [44105274182](https://github.com/Per5on/spestoslav/actions/runs/44105274182): passed Android10navigation, real locality selection, camera permission/preview, image barcode decode and language/version checks. |
| Successful007artifact | [Download ZIP](https://github.com/Per5on/spestoslav/actions/runs/44105274182/artifacts/14338178842). APK75,567,381bytes; test signing, not Google Play upload signing. |
| Successful APK SHA256 | `3c39c2e386fd42908d4da36a4c3c3d78a3b4b5df3877d82d20cffc3c0a77f664` — downloaded checksum verified. |
| Backend rollout43b239d | [44112851589](https://github.com/Per5on/spestoslav/actions/runs/44112851589), exact-head CI passed. |
| Latest backend metadata codef28fe64 | **98local PostgreSQL16/Bulgarian OCR tests passed**; [exact-head CI44115959801](https://github.com/Per5on/spestoslav/actions/runs/44115959801) passed. |
| Frontend checks | TypeScript, model/cache/metadata/font/network/legal-sync tests passed. Functional, menu, legal and complete workflow browser suites passed without JS errors; injected transient/permanent network failures verified. These use labelled simulations. |

APK preview metadata: sequence007, app version0.5.0, versionCode7, nameСпестовник07. API version0.6.0 is independent of app version. Use the007branch workflow, not main’s older Android workflow. No007GitHub release/tag or Google Play upload exists.

Local evidence: `/workspace/work/preview007-native-pass-02/`, failed `/workspace/work/preview007-native-attempt-01/`, `preview007-network-regression-02/`, `preview007-functional-network-fix-01/`, `preview007-neon-validation-evidence.json`, and `preview007-api-final-metadata-tests.log`. Keep sequences immutable.

## Deployment and database state

- Render: owner-confirmed **My Workspace** `tea-dbqur9jrjlhs73cga8eg`, service `srv-dbs313ei0phs73bvvd00`, https://spestoslav-api.onrender.com . Live source9ba223de/API0.6.0, deployment dep-dbua0l6k1f9s739t83d0. Readiness, both1000-item snapshots, nine HTTPS images and feedback availability verified after deployment. Initial transition probes timed out; subsequent full probes passed.
- Service tracks **main**. Although metadata says autoDeploy=yes, no automatic deploy queued; public-Git-URL services require manual deployment per Render documentation. Backend PR #17 merged as `9ba223de25942d2c1e862b49a5ca93087f24d9c9`; Render deployment `dep-dbua0l6k1f9s739t83d0` is live, API0.6 and readiness verified. Deployment was monitored to `live`; public workload/endpoints verified against the resulting source.
- Saved configuration: Brevo provider, deliverydisabled; sample endpoint enabled only after opt-in/isolation evidence was accepted by automatic review. Existing unrelated variables preserved. No password/key values recorded here; a saved setting is not proof it is active in the running deployment.
- Neon project `long-resonance-77491878`, database `bgprices`, shared preview `br-snowy-morning-baym8iw6`: checked after guarded sync:1000groceries,1000technology,5fuel products;139stores/1inactive;5291localities;0current prices. Techmart identity inserted without any invented stores; existing grocery/store hashes unchanged.
- Isolated validation `br-polished-unit-bafzpcnc`:0008+1000technology identities/products tested twice. Product hashes identical; grocery/store hashes match shared preview. Techmart/five-fuel additive statements passed twice on this clone:1000technology products,5fuel grades,1active Techmart identity,139stores/1inactive and0prices. Shared application completed with repeated-import catalogue hash `3a0e57412404b37aab7fde8c0f190bc2`; original grocery hash `3fba65f409a580ac675785c9b3de05b9` and store hash `04e63b3a71007f354ce79db77a06d8be` preserved.
- Recovery copy `br-ancient-wildflower-bambdbd4` (`recovery-before-preview007-a96f741`), no compute, retained before shared writes. Older recovery `br-silent-leaf-bajr7isp` retained. No branch deletion/purge authorized.
- Runtime model/schema comparison found only unused legacy `user_submissions.locality_id` absent; no active route uses it. Do not add/drop speculative legacy fields.
- Fuelo public access/API key remains unavailable; no verified station-price integration. Official directory links/chain identities are not proof of real-time price/stock coverage.

## Exact next actions

1. Fresh Android run44149787807 passed for app5a1abb0; APK, logs/XML/screenshot inspected and checksum verified. Provide artifact14360295033 to owner. Email is explicitly excluded; do not block on setup or ask again for build permission.
2. Handoff/status/activity updated with final source, test and artifact evidence; preserve these checkpoints. Backend557d900/100tests/CI44121768070, shared repeatable sync and live API0.6 deployment9ba223de are complete. Do not repeat shared writes just to resume work.
3. Keep deliverydisabled. Brevo private account/sender/key setup and real delivery acceptance are later work, not this APK's gate.
4. Successful managed-account/private receipt/storage/worker acceptance and physical-device testing remain to be evidenced with legitimate fixtures. Rejection boundary checks, mocks and local tests are not successful live account/upload proof.
5. Complete measured optimization/header/ABI/R8 trials and three separately evidenced complete final passes before claiming full release readiness. Preserve all numbered releases and do not publish to Google Play as part of this build.
6. PR15's separately reviewed five-store inventory import remains unapplied. Complete privacy/account-deletion/signing/verified-price-source requirements before the Google Play test build after007. There are currently zero verified live prices and no verified GTIN coverage; do not misrepresent catalogue metadata as live offers.

## Guardrails and useful references

No fabricated branches, coordinates, GTINs, live prices or closure status. No CAPTCHA. No automatic paid upgrade. No bulk seed replacement, locality/barcode/table/receipt purge or recovery-branch deletion without a separately approved measured proposal. Keep saved-list key `spestovnik-preview-001`. Do not remove `comparison.cheapest`, active web-preview dependencies or intentional package imports.

See `PREVIEW_007_API_ROLLOUT.md`, `FEEDBACK_SETUP.md`, `TECHNOLOGY_1000.md`, `RETAILER_SOURCES_007.md`; app-branch `PREVIEW_007_PLAN.md`, `PREVIEW_006_BACKLOG.md`, `TERMS_AND_PRIVACY.md`, and inventory reconciliation docs on PR #15. Shell GitHub REST credentials expired during this session, but git push and the GitHub connector still work; use connector tools for CI/PR/artifact reads rather than exposing tokens. Direct shell PostgreSQL failed; connector transactions worked. Keep credentials private and distinguish local, CI, deployed and live-data evidence in every status report.

## Project communication archive

[Project communication](PROJECT_COMMUNICATION.md) preserves the available conversation and decisions alongside the verified [activity log](ACTIVITY_LOG.md).

### Sofia live data checkpoint (23 November 2026)

The owner accepts an indicative online offer when the retailer has an active physical store in the selected locality. Complete branch quotes have priority for that retailer. A verified Techmart basket total of €303.99 in Sofia returned no quote for the same retailer in Мадан. The live merchant directory is paginated and includes 34 Sofia technology branches, 113 fuel stations and 46 grocery stores. Seven licensed illustrative WebPs are linked in both catalogues. [Backend correction and CI](https://github.com/Per5on/spestoslav/pull/22) · [Deployment](https://dashboard.render.com/web/srv-dbs313ei0phs73bvvd00/deploys/dep-dc20hud9fdbs73c2rufg)

Run the reviewed sources with the backend Python environment. Each command prints an additive import to stdout for review and validation on an isolated database. Review the exact matched rows and freshness before applying to the shared preview. The commands require no API keys for collection. Database write credentials stay server-side.

```sh
python scripts/collect_burlex_branch_prices.py --store 'БУРЛЕКС БАНИШОРА'
python scripts/collect_burlex_branch_prices.py --store 'БУРЛЕКС ЛОЗЕНЕЦ'
python scripts/collect_techmart_offers.py --sku 46637 --sku 43832 --sku 43957 --sku 46638 --sku 45769
python scripts/collect_karai_fuel_offers.py
```

Burlex supplied 875 regular branch prices and Techmart supplied five online prices. Both use a 12-hour observation freshness window. KARAI supplied 17 indicative chain prices for A95, diesel and LPG across six chains. That source uses a 24-hour observation window. Credit KARAI Fuel Index under CC BY 4.0 in „За приложението → Трети страни“. A98+ and premium diesel remain uncovered by this feed. [Burlex official table](https://burlex.bg/kolkostruva/) · [KARAI methodology](https://karai.bg/fuel-prices/indeks#metodologiya)
Burlex supplied 875 regular branch prices and Techmart supplied five online prices. Both use a 12-hour observation freshness window. KARAI supplied 17 indicative chain prices for A95, diesel and LPG across six chains. That source uses a 24-hour observation window. Credit KARAI Fuel Index in the UI under CC BY 4.0. A98+ and premium diesel remain uncovered by this feed. [Burlex official table](https://burlex.bg/kolkostruva/) · [KARAI methodology](https://karai.bg/fuel-prices/indeks#metodologiya)

No recurring refresh is configured. Complete refresh scheduling, wider coverage and the remaining live workflow checks before requesting explicit beta APK approval.

### Daily price-source checks

The owner requested daily checks for „Храни“, „Техника“ and „Горива“. The GitHub Actions workflow runs at 11:17 UTC and retains a JSON report for each category. The approved sources are the two Sofia Burlex stores, five Techmart SKUs and the KARAI public chain feed. The runner uses public source endpoints. Reports contain source availability, dates and counts. Publication to the app database remains a separate operation.

Use the official „Колкострува“ open archive as an additional grocery source after matching exact merchant, branch and product and checking currency and date. The reviewed archive from 22 November has 63 retailer CSV files. Its Burlex section includes Sofia locations „Надежда“ and „Свобода“. The daily check confirms that the latest dated archive can be downloaded. It does not transfer prices between branches. [Open archives](https://kolkostruva.bg/opendata)

For technology, matched Xiaomi Redmi A7 Pro 4/64 Black by GTIN 6932554493271 on Techmart and Technopolis. Technopolis disallows general automated requests. This is a manual cross-check until an authorized feed is available. For fuel, Eco Petrol publishes prices for its own chain. Fuelo offers an additional station-level channel with eligible API access and station mapping. Euro-Lev is an upstream source of KARAI, and the European Commission bulletin is a weekly national reference. [Product match](https://www.technopolis.bg/bg/Smartfoni-i-mobilni-telefoni/Smartfon-GSM--XIAOMI-REDMI-A7-PRO/p/510626) · [Eco Petrol](https://www.ecopetrol.bg/) · [Fuelo API](https://developers.fuelo.net/docs) · [EU reference](https://energy.ec.europa.eu/data-and-analysis/weekly-oil-bulletin_en)

### Public data and responsiveness audit

#### Public sources

| Source | Verified scope and use |
| --- | --- |
| [КЗП „Колкострува“](https://kolkostruva.bg/opendata) | The recent archive contains 63 retailer CSV files with settlement code, branch, retailer product code, regular price and promotion. Locality, retailer and branch can be reconciled before staging a price or address. Product codes belong to the reporting retailer. Cross-retailer product joins need a verified identifier and exact package. |
| [НСИ ЕКАТТЕ](https://www.nsi.bg/nrnm/ekatte/archive) | The 2025 JSON archive yielded 5,256 coded localities, including `68134` for Sofia. The shared database's 5,291 rows use GeoNames. Build an official-code cross-reference against existing IDs using locality, municipality and region, and manually review ambiguous matches. Keep existing IDs for saved locations and branch links. |
| [GS1 България](https://www.gs1bg.org/bg/services/product-catalog-bg/) and [Verified by GS1](https://www.gs1bg.org/bg/get-a-barcode/barcode-check/) | Manufacturer and brand-owner GTIN, package and unit data can support high-confidence product matching and barcode lookup. Confirm the terms for automated or bulk reuse. Every imported mapping should identify its source and match the exact variant and package. |
| [Open Food Facts](https://openfoodfacts.github.io/documentation/docs/Product-Opener/api/) and [Open Prices](https://openfoodfacts.github.io/open-prices/guides/data/) | Supplemental packaged-product metadata and community price evidence. The public country query returned 337 Bulgarian observations, with 172 dated on or after 23 August 2026. Review ODbL attribution and share-alike before combining with the app database, and the separate CC BY-SA terms before reusing images. Keep freshness and branch verification separate. |
| [EU EPREL](https://energy-efficient-products.ec.europa.eu/suppliers_en) | Manufacturer model data, energy labels and product fiches for covered appliances. GTIN availability varies. Use this to identify models or link labels, and follow public API terms before bulk access. Price and local stock need separate evidence. |

First stage the minimum fields needed for exact joins. Use official locality codes, merchant identity and reviewed addresses for branches. Use GTIN or a verified manufacturer model and exact variant for products. Preserve each record's source and observation date. Keep unreviewed rows separate from the current price catalogue.

#### Database and application measurements

- Read-only Neon diagnostics measured a 15 MB database. Statistical bloat estimates showed 416 kB of waste across three tables. The shared branch had 5,291 GeoNames localities, 285 active stores, seven image mappings and zero verified barcode rows. No catalogue imports or database maintenance ran. `pg_stat_statements` was unavailable, so there is no production query ranking.
- The deployed locality-wide Sofia price request returned 875 grocery rows across two pages, about 40 kB compressed. Every category downloaded those same rows. The candidate adds a category parameter while retaining older API calls and ships confirmed price state as soon as its source and branch list resolve. In a browser fixture, confirmed grocery prices appeared while the indicative request was deliberately held.
- Candidate product search caches normalized names and package text for the active search. A desktop Node microbenchmark used 2,000 catalogue records and 120 warm queries, with identical ordered results across both implementations. The filter p50 changed from 8.32 ms to 0.12 ms and p95 from 10.93 ms to 0.20 ms. Index preparation took 26.18 ms for both categories combined. These timings exclude rendering, network and Android device behavior.
- Cold service requests, slow networks, image decoding and long-list rendering still need separate measurement on the approved Android device. Warm live catalogue requests in this sample took about 0.49 s to first byte and compressed to 41 kB for groceries and 53 kB for technology. Keep cached navigation responsive and show catalogue or price progress separately from those reads.
- Database rewriting offers little space benefit at this size. Continue normal vacuum maintenance. As ingest volume grows, inspect duplicate observations and retention separately on a disposable branch. Archive reviewed history by policy and keep the small current-price table on the read path. Avoid dropping indexes solely because usage counters are low or missing.

### Beta_10.8 public-data pilot

The tracked manifest records the two sources for each of four handset GTINs and the exact NSI locality records. The government archive is pinned by SHA-256. Before applying the rendered SQL, verify the counts on a disposable PostgreSQL branch. Apply the schema and the rendered data as a single guarded transaction on the legacy shared preview. The Alembic chain uses migration 0009 for the same locality table.

```sh
curl -fL https://kolkostruva.bg/opendata_files/2026-11-22.zip -o /tmp/spest-kzp-2026-11-22.zip
python scripts/prepare_beta108_public_data.py --archive /tmp/spest-kzp-2026-11-22.zip > /tmp/spest-beta108-public-data.sql
```

The import matched 676 regular grocery observations at Burlex Надежда and 682 at Burlex Свобода. They are dated 22 November and go to historical observations. Existing locality IDs, branches, products and current-price rows were preserved. The exact variant GTINs are independent of the phone build and available through the existing barcode endpoint. [Manifest](../data/public/beta-10.8.json) · [Changelog](../CHANGELOG.md)


### Beta_10.8 source credits

„За приложението → Трети страни“ collects links for data and prices, merchant addresses, photos and icons, and the software and services used by the app. Photo authors and applicable licenses are credited there. The catalogue and fuel screens keep the information needed to interpret photos and prices. Record-level source references stay available for data verification. Keep the source section current when introducing a feed, provider or licensed image. [Third-party source list](../mobile/src/navigation/thirdPartySources.ts)

**Beta_10.8 delivery.** The signed ARM test APK for source `cb8d736` passed Android CI for `arm64-v8a` and `armeabi-v7a`. Both hosted PostgreSQL jobs passed. Physical installation and camera scanning are pending. [APK artifact](https://github.com/Per5on/spestoslav/actions/runs/45191123258/artifacts/14826956549) · [Android run](https://github.com/Per5on/spestoslav/actions/runs/45191123258) · [Backend checks](https://github.com/Per5on/spestoslav/actions/runs/45191136452) The hosted build is an internal test-signed APK. Test the installed app's camera and barcode scan, and check the managed password recovery and feedback after their respective backend rollout and mail setup. [Full changelog](../CHANGELOG.md)

**Bug-fix build 015.** The APK is ready for device testing. Varna and Veliko Tarnovo received verified branch updates, and the approved KARAI feed was refreshed. Finish the staged recurring publisher and check managed recovery on the live backend. [Build and rollout notes](BUG_FIX_015.md) · [APK artifact](https://github.com/Per5on/spestoslav/actions/runs/45210084849/artifacts/14836831458) · [Android checks](https://github.com/Per5on/spestoslav/actions/runs/45210084849) · [Backend checks](https://github.com/Per5on/spestoslav/actions/runs/45210224790)

### 2026-12-12 · Owner decision for Preview 024 and later

The owner accepts prices from kolkostruva.bg, retailer listings, broshura.bg and Fuelo as already verified at source. One identified source is sufficient. Drop the earlier requirement for independent confirmation or a second matching quote. This includes indicative Mini Mart and technology offers. Use Fuelo first for fuel and KARAI as a fallback. A missing second source never blocks display or renewal.

Keep the source, observation date, applicable location, product model or pack, currency and promotion conditions. Show cached prices with their dates until refreshed. Label chain averages and sample offers as indicative. Continue checking import accuracy and app delivery. Release approvals and source access requirements remain in place.

### 2026-12-16 · Owner agreement — continuation from Preview 024 alpha.5

**Authorized starting point.** Continue the Спестовник work from [`preview/024-alpha5`](https://github.com/Per5on/spestoslav/tree/preview/024-alpha5), starting at source commit `ec760795b1432c749c586e689488f207a7e8fcdf`. This is the user's explicitly selected continuation branch. Preserve its existing app design and working functionality. Do not recover, switch to, or revive an unrelated historical branch.

**Working agreement.** Work literally to the owner's requirements, one phase and one step at a time. Do not expand scope, invent requirements, or perform unrelated cleanup. Preserve maintainability, security, source traceability and regression protection. Report what was actually inspected, changed and verified; distinguish code-level evidence, automated tests, live service evidence and physical-device evidence. Do not claim a check passed unless it was run and its result inspected.

**Authorization and approval boundaries.**
- The owner has authorized analysis and continued implementation of the requirements below on the selected preview branch.
- Do not commit product-code changes, push additional branches, merge, deploy, publish, trigger builds, install dependencies, change service/settings/secrets, or run unrelated workflows unless the owner explicitly approves that action.
- A documentation-only commit adding this agreement is authorized by the owner's instruction of 16 December 2026. It does not authorize product-code commits or build/deployment actions.
- Prepare a preview using the actual app components, styling, navigation and visual identity in this branch. Do not substitute a newly invented design or generic mockup. Present the preview for owner review before any build commits. Apply only requested/approved corrections. Stop at approval gates and ask before proceeding where approval is required.
- Do not make additional checks beyond those needed for the current authorized step. No destructive data changes, database imports, source publication, or production writes without separate explicit approval.

**Implementation sequence.**

1. **Phase 1 — source and algorithm diagnosis.** Inspect the current Храни and Техника collection, matching, publication and read paths. Establish why Техника currently exposes only Техмарт, compare the algorithms and identify which Храни mechanisms are reusable without regressions. Evaluate the requested sources: kolkostruva.bg, retailer listings, broshura.bg (`/i/3` for Храни and `/i/5` for Техника), and Fuelo; retain KARAI as the fuel fallback. Follow the 12 December owner decision immediately above: a source accepted by the owner as verified at source does not need an independent second quote or confirmation. Preserve source, observation date, applicable location, exact product/model or pack, currency and promotion conditions; retain freshness and indicative-price labelling. Do not infer availability or coverage from catalogue metadata. Deliver a concrete diagnosis and source/algorithm recommendation before broad implementation.

2. **Phase 2 — data architecture and refresh performance.** Based on Phase 1 evidence, design compact accessible price datasets and efficient routing/refresh. Evaluate three category clusters (Храни, Техника, Горива) only if they provide a demonstrated benefit. Avoid redundant requests and processing; preserve provenance, timestamps, locality/model/pack identity, and cached-price interpretation. Do not apply database or production changes without the required separate approval.

3. **Phase 3 — synchronization and chain hours.** Remove manual Refresh controls from Храни and Техника. Implement the requested daily 07:00 background price sync and refresh on app opening, with safe cached-price behaviour and clear freshness. Collect official chain working hours, expose them in the three-dot menu, and refresh those hours monthly on the 6th. Verify schedules and failure/retry behaviour before claiming completion.

4. **Phase 4 — catalogue cards, logos and dates.** Preserve thumbnail dimensions. In Храни keep the product name on the top text row and remove the separate weight-only row. In Техника reduce card height by consolidating the last three information rows into one. Format the last-price label compactly, e.g. `последна цена - 09.12.2026`, consistently across the app while preserving correct underlying date values. In Горива show the corresponding station/chain logo before the vendor price for every fuel type. In Техника position the logo before and spanning both price rows.

5. **Phase 5 — navigation, receipts and languages.** Move the shopping cart out of the header's three-dot menu to immediately before it. Move Търговски обекти into About. Receipts must have the three sections Храни, Горива and Техника. Remove French and German while preserving the other supported languages.

6. **Phase 6 — location, About and footer.** After a city is selected from search, show its name bold and uppercase. Make the search field entirely white with no green hint. Add a concise app description in About. The footer should contain only the statement that photos are illustrative.

7. **Phase 7 — integration, regression and owner preview.** Check the existing Храни behaviour, multiple vendors and prices in Техника, fuel prices/logos for all fuel types, card dimensions and text, date consistency, scheduled sync and chain hours, cart/menu/navigation, receipt sections, remaining languages, About and footer. Use a preview based on the real app UI. Gather owner feedback and implement only approved corrections. Do not create a product-code build commit or trigger a build until the owner has reviewed the preview and explicitly approved the next gated action.

**Immediate next action:** continue Phase 1 on `preview/024-alpha5`; report the evidence-based diagnosis and proposed implementation boundary before moving to the next phase.


### 2026-12-16 · Clarification — working language, existing daily refresh, and Neon database

**Language rule — authoritative correction.** Development work and all communication with the owner remain in **ENGLISH**: chat, analysis, technical plans, code comments, documentation, reports and handoff notes. The **Спестовник app and all user-facing app content remain in BULGARIAN**. Do not infer the development/chat language from the app's UI language. This clarification overrides any contrary wording elsewhere in this handoff. The assistant previously inverted this distinction; that was incorrect and must not recur.

**Daily price refresh is an existing requirement/mechanism to inspect, not a feature to assume is absent or newly invent.** The owner states that a daily refresh already runs and should update prices when new brochures become available. Before proposing changes, inspect the existing scheduled workflow and collectors to establish what runs, when it runs, how new brochure publications are detected/fetched, how offers are parsed and published, and what happens on failure. Preserve and improve the existing daily refresh rather than replacing it with a duplicate schedule. The separately requested app-open refresh remains in scope. Do not claim brochure-aware updating works until verified from code and, where authorized, actual run evidence.

**Neon target identification.** The Neon project visible to the connected account is named `bg-prices-preview`; its default branch is `preview`. The price database is named exactly `bgprices` (not Neon’s default `neondb`). Use the explicit `database_name: bgprices` when inspecting or querying this database. A separate database, `spestovnik_thumbnails`, also exists in the same project and must not be confused with the price database. Do not conclude that the app cannot connect merely because the database name differs from the project name or Neon default database name. Trace the app's actual connection configuration and API wiring to determine whether it points to this project/branch/database; do not expose credentials or change connection settings without approval.

**Additional source discovery.** The owner explicitly requests finding additional price-information sources and expects website price scraping to work. Search for further relevant official retailer product pages, chain catalogues, online shops, and brochure publishers for Храни and Техника, plus applicable fuel sources. Evaluate each source for accessible product/offer pages, stable identifiers and exact product matching, price and promotion fields, locality/scope, validity dates, update cadence, robots/terms/access constraints, and parsing reliability. Record viable sources and blockers; do not invent successful scraping or publish unverified data. Retain the 12 December policy: an owner-accepted source verified at source is sufficient; a second independent quote is not a prerequisite for displaying or renewing its price.


### 2026-12-16 · Canonical Neon database topology and naming

Before inspecting, changing, or discussing any database connection, read [NEON_DATABASE_TOPOLOGY.md](NEON_DATABASE_TOPOLOGY.md). It is the canonical project/branch/database naming and linkage map for future developers and Codex sessions. Keep the current names unchanged: Neon project `bg-prices-preview` (project ID `long-resonance-77491878`), default branch `preview` (branch ID `br-snowy-morning-baym8iw6`), price database `bgprices`, and separate thumbnail database `spestovnik_thumbnails`. The name `spestoslav` in `backend/.env.example` is a localhost sample, not proof of a hosted database. Do not conflate the GitHub repository, Neon project, Render service, and PostgreSQL database.

**Current blockers:** Managed Neon Auth metadata and its `neon_auth` tables are tied to `bgprices`; post-rename behaviour is unverified. Render connection/Auth variable values and GitHub Actions DB secret values are not readable through the connected integrations, so their actual targets remain unverified. Do not rename or change connection settings until these dependencies are resolved and a separately approved cutover plan exists. No names or settings were changed by this documentation update.
