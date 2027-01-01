## 17 November 2026 — authorized email-excluded recheck and build

- Found two doubled-percent product names in isolated raw SQL transport. Fixed versioned renderer; regression tests round-trip all1000 identities twice and preserve existing aliases, brands, inactive flags and barcodes.100 PostgreSQL/OCR tests and both SQLAlchemy CI legs passed at557d900.
- Retained recovery; applied guarded additive shared sync, replayed identical hash.1000groceries+1000technology+5fuel,139stores/1inactive unchanged,0prices. Inventory PR15 not imported.
- Merged backend PR17 as9ba223de; Render deployment dep-dbua0l6k1f9s739t83d0 live, API0.6/ready verified. No automatic deploy was queued; public-Git-URL services require manual deployment per Render documentation.
- Public snapshots, all nine HTTPS sample images/credits, required national chains, canonical Sofia filtering and rejection boundaries verified. Sofia:46grocery branches,0technology/fuel branches. Feedback deliberately unavailable; no provider/email transmission.
- App5a1abb0 includes exact tested backend and actual decoded-image native assertions plus fivefuel choices. Backend CI44149787804 passed; Android44149787807 PASSED, actual decoded Food/Technology images, five fuel choices, camera and synthetic barcode decode. Artifact14360295033 downloaded, ZIP/APK checksums matched, screenshot inspected; APK75567529bytes/SHA25636cf2c5bb17d9021bc0bf7edd0989907f9017218fc6ea9b646b235a50e9312ba. Preserve previous successful/failed artifacts. Email intentionally excluded, no publication. Optional local Chromium live visual probe blocked by environment certificate trust; not counted as a pass, Android/Python HTTPS checks passed.

# Project activity log

Append dated entries. Keep the current resume point in `PROJECT_STATUS.md`; older entries are historical evidence, not current test/deployment claims.

## 16 November 2026 — Preview 006 code, connections and source checks; candidate build started

- **Code:** CI backend run 43869099648 passed at `7b861b0`. Android run 43869099618 failed at Android 10 smoke/emulator startup (`adb` exit 255); APK artifact uploaded, but no passing native smoke proof. Do not count this as a green release gate.
- **Connections:** Render `spestoslav-api` serves from `main`, not candidate branch. Recent request logs show HTTP 200 for product and fuel store endpoints, but response-body completeness and real-world performance remain unverified.
- **Sources (shared Neon preview branch):** read-only SQL returned 29 retailers, 139 store branches, 1,000 products, 5,291 localities, **0 product_images**. By category: fuel 7 retailers/2 active branches, groceries 14/134, technology 8/2. Missing images are confirmed backend data deficiency; petrol station coverage is minimal. No production data was modified.
- **Build initiation:** candidate metadata changed to `006` / `0.4.0` in `mobile/preview.json`, `mobile/package.json`, lockfile and preview registry. GitHub Actions Android run [43871290741](https://github.com/Per5on/spestoslav/actions/runs/43871290741) and backend run [43871290244](https://github.com/Per5on/spestoslav/actions/runs/43871290244) started at candidate SHA `452ef0c`. Automatic publication stays blocked on `codex/preview-006`.
- **Release blocked** until data gaps, Settings, feedback email and location performance are fixed and three complete green verification passes are documented on final code.

## 16 November 2026 — Preview 006 backlog and initial backend triage

- Owner reported Settings visual requirements (black text/white background, compact button icons, optional two columns), missing stores/stations/images and slow locality search. Created `docs/PREVIEW_006_BACKLOG.md` with backend-first investigation, frontend follow-up and three-pass release gate. Linked it in Codex handoff.
- Source review: `mobile/src/catalog/useCatalog.ts` initializes stores empty and fetches them **only if localityId exists**; fuel skips product loading. `LocationPicker.tsx` debounces 300ms but permits a 60-second timeout. These are code-level findings, not proof of live root cause.
- Render service inspection: `spestoslav-api` is configured to deploy from `main`, not either feature branch; its health-check path remains blank. Recent application logs show successful HTTP 200 for paged grocery products and a fuel stores request, but HTTP 200 does **not** establish nonempty response bodies. Further response-count and latency checks are required before declaring backend healthy.
- Preview 005 release remains published; do not modify its artifacts. The post-preview branch is experimental and not release-ready.

## 16 November 2026 — post-preview branch isolation (not a release)

- Owner instructed: leave Preview 005 verification and realization pending on PR #9, and create separate source tree `Test_postpreview-005` for Issue #10 toolbar/feedback work. Opened draft PR #11 against Preview 005 branch; no application changes or numbered APK publication have yet occurred on the new branch.
- Post-preview candidate may become Preview 006 **only by later owner decision** after three full verification passes and a fresh 006 build with updated metadata; it must never replace or masquerade as Preview 005. Earlier numbered releases remain untouched.
- Added a GitHub Actions job-summary/log note for post-preview builds and disabled automatic numbered release publication on this branch. Preview 005 remains independently pending.


## 14 November 2026 — recovered conversation and backend rollout

- Owner requested handoff/Issue #1 review, latest-main inventory work (Mini Mart, T MARKET, CBA), official-source checks, preview DB sync and PR evidence; preserve Android UI during backend work.
- Backend audit repaired locality/database compatibility, Alembic/model consistency, psycopg URL handling, verified/fresh price visibility and authenticated write/review/receipt flows. Separate PR #2 holds inventory research; PR #3 merged backend work, followed by merged PR #4 for scoped GitHub OIDC receipt OCR.
- Owner explicitly selected Render My Workspace. Deployed API reached 0.4.1; exact earlier test/deployment details are in `BACKEND_READINESS.md` and merged PRs. Historical six-test/47-test claims are superseded by later 58-test coverage, not evidence for future code.
- Owner suggested Fuelo; official API/terms checked, station access requires a key the owner does not have. Adapter remains disabled; pending unknown-certainty observations cannot become verified station prices automatically.
- Owner supplied two DOCX references, the three-screen illustration and gold piggy-bank logo. Confirmed green header/orange selections and four tabs plus separate searchable location dropdown. Preserved original assets and recorded `FRONTEND_BRIEF.md`.

## 14 November 2026 — numbered preview and Android build

- Owner requested a testable artifact and sequential preservation. Created immutable interactive preview 01 using a backend snapshot, supplied logo/photos, four tabs, shared locality, product multiselect, list controls and honest missing-data/scan states.
- Preview interaction checks passed, including narrow widths, state saving and no external runtime requests.
- Owner requested an APK and authorized implementation. Added native screens/live reads, saved basket/locality, manual barcode lookup and standalone APK CI, separate package `bg.spestoslav.preview`. PR #5 opened.
- Fixed two real build failures: obsolete SDK `tools` package in setup action and an incompatible transitive expo-font peer; pinned SDK 54-compatible fonts. A duplicate same-code build was canceled, not claimed successful.
- Final preview 001 build 43600409741 at 5daa807 passed standalone compilation, signing verification and Android 10 launch/tab/basket/scan-label smoke checks. Backend matrix 43600409766 passed both SQLAlchemy families.

## 15 November 2026 — continuity and comprehensive cleanup

- Owner requested that the project remain ongoing with persistent notes, then requested a beginning-to-current audit, fixes, unnecessary-code cleanup and readiness before giving the next feature step.
- Reviewed conversation/reference extracts, Issue #1, handoffs, current source/PR/build status. Added repository entry instructions and persistent checkpoint/log rather than relying on a process staying open overnight.
- Downloaded preserved preview 001 via GitHub connector after shell artifact host denied access; checksum matched. Inspected actual emulator screenshot. Prerelease asset upload failed with HTTP 401; publication remains unverified.
- Audit fixes in progress: unused/duplicate Python imports; bounded receipt queue locking; transliteration filtering; basket limit; redundant state/request work; outdated docs/actions; patched Python dependencies; compatible JS dependency fixes and guarded build-tool patches. Preserve 001; cleaned build becomes 002.
- Next: finish/verify corrections, commit/push PR #5, wait for exact-code CI and emulator results, append final evidence and mark audit ready. No new feature phase until owner's next instruction.

### Verified audit completion

- Cleaned application source `91ea05e`: backend run 43704406362 passed 58 tests per PostgreSQL matrix job; Android run 43704406411 passed standalone build/signature/emulator checks and published 002. PR #5 merged as `ca7f4c5` under the existing rollout authorization.
- Published APK 002 digest `693c45f72c197cc4cf205a3f61daeba8fb8901a15ff2fbc8222a5adcc4218e3e` matched the downloaded artifact. Preview 001 and source artwork remain preserved. Browser regression and warm live-read/auth-denial checks passed; real prices remain unpopulated.
- Fixed two canonical region aliases in the seed; all 116 rows validate against locality triples. Updated vulnerable Python/build dependencies and applied tested guarded compatibility/security patches. npm reports the upstream deepmerge version despite the local fix; no zero-advisory npm claim.
- Render monitoring found an empty HTTP health-check path and no recent error-level logs. `/ready` itself passes. The connector cannot edit service settings; this one external configuration item is explicitly unresolved.
- Saved the final checkpoint and an idempotent release guard: documentation-only changes preserve existing app-tree assets rather than overwrite them. The next changed app release is 003.
- Next: verify the latest main CI/deploy state at session close, then **wait for the owner's next development instruction**. Keep this project ACTIVE and resume from status/log, not from the full historical conversation.

### Scheduled-worker final check

- Discovered the latest scheduled OCR run failed on a 30-second read timeout during API startup (run 43699395724). Corrected the runner with a bounded read-only warm-up before identity/claim requests; never retry a mutation that might already have claimed work. Two regression cases cover timeout/503 recovery and bounded failure.
- Next validation gate: current-main backend matrix plus an actual manual-dispatch OCR run; retain their linked outcomes before final readiness. Android 002 source/artifact stays unchanged.

### Runtime verification and pause point

- Worker follow-up `b87423b`: 60 tests per PostgreSQL matrix job passed (43705642152); real authenticated OCR run 43705642164 passed with 0 queued jobs. Cold-timeout behavior has mocked regression coverage, not a claim of full OCR accuracy.
- Render had queued no automatic update; clean rebuild `dep-dbsor8gn74is73ag7b9g` reached live on exact runtime commit `b87423b`, with Pillow 13.0.0 confirmed in build logs. Post-deploy public reads/readiness and authentication-denial checks passed. Final continuation commits are documentation/release metadata only.
- Durable original inline preview copied unchanged to `docs/references/preview-001.html`; `preview-sequence.json` records 001 and 002, next 003. Published APK 002 link/hash are in the checkpoint.
- **ACTIVE, audit complete; await owner's next instruction.** Do not restart history review, implement additional features or claim the unresolved Render health-check setting was changed. Recheck latest CI/deploy state on resume and read only missing detailed references as needed.

## 15 November 2026 — preview 003 requested and implementation started

- Owner removed Home and its related data, lower ribbon and postal search/storage; ordered upper tabs Food/Technology/Fuel/My list. Requested three-dot settings, six interface languages, saved font size, compact header/search/location, larger photos, one-second green add feedback, money-bag sample logo and an actual snapshot. This supersedes earlier visual decisions.
- Added source migration 0006; isolated Neon transaction on br-crimson-feather-balgu231 removed Home/postal while retaining all 5,291 localities and 139 branches. Catalog went 38 to 29 retailers (nine Home entries), with no Home products/branches/receipts to remove in the actual shared snapshot. Created no-compute recovery copy br-frosty-star-badgjcyw. Shared DB is unchanged until new API rollout.
- Implemented the UI and extracted money-bag logo from the supplied reference. Old active piggy asset removed; historical source images/001/002 artifacts preserved. Added complete UI dictionaries for six languages, font preferences, name-only picker and larger product photos without taller default cards.
- Local TypeScript/model checks and real-API browser regression passed, including flash duration, preserved selection/basket/preferences, all six languages and narrow/large-font layouts. Final native/PostgreSQL CI, staged shared migration and snapshot remain the next gates.

### Preview 003 completed; owner refined the catalog row for 004

- PR #6 source 293c4be: PostgreSQL CI 43709020828 passed 61 tests in both SQLAlchemy jobs; native build/signature/Android 10/publish run 43709020956 passed. Published immutable 003, APK digest bf02e1ec78f6d1b140fa6b92ff702a30c3aa2fa2279f2cabf465d688a7837f58, and inspected actual emulator image.
- Merged 538bd9a and deployed API 0.5.0 as dep-dbsppd8n74is73aimkc0. Only after version/readiness/name-only checks passed was the tested shared retirement transaction applied. Verified 5,291 localities/139 branches unchanged, 29 retailers, Home zero and postal storage zero. UUID/address digests match pre-change; locality CSV identity digest matches DB.
- Owner asked Products/Stores to move before Refresh on one row, then asked automatic button-font sizing. Implementing as 004 to preserve already published 003. Compact toolbar removes one full row; shared button/tab text fits readable single-line labels while retaining 44-point targets. Live-API browser tests passed all languages at 320px and 130% font, plus prior functionality; native 004 checks and final snapshot are next.
- Architecture question answered: React Native/Expo/TypeScript + Python/FastAPI; Neon PostgreSQL and Render. Node.js is app/build tooling, not the API backend.

### Preview 004 delivered; next step pending

- PR #7 source bbc7b9a merged as 332ae57 after backend 43711564924 (61 tests per matrix job) and Android 43711564982 passed. Verified downloaded APK checksum 20e0e265ce8ed0e421c3a4b5d72f8bdcabb1cfe6b132bcc7e7a041230fbfc5e9 and inspected actual Android 10 image. Release android-preview-004 is public; 001–003 remain unchanged. Catalog and durable snapshots updated; next version 005.
- Shared backend/data/scripts are identical to live 538bd9a; public readiness passed, no repeated migration/deployment. Updated stale checkpoint Home/postal/deployment wording.
- Owner deferred other tab button layouts and asked about comparison/API complexity. Explained existing comparison foundation, need for reliable verified feeds and product matching, and retailer-by-retailer access uncertainty. Do not start new integrations without the next instruction.
- ACTIVE, current requested refinement complete. Resume from this checkpoint and linked results, preserving all numbered artifacts.

## 15 November 2026 — grocery categories approved; monetization under review

- Owner approved the proposed grocery category structure. Target remains 1,000 verified grocery records, with generic search groups, exact product identities and retailer offers separated. No bulk import or source integration has been executed under this review.
- Reviewed uploaded monetization notes (Поставен текст.txt, file_000000001ba0821087dde4ea5ff6b08a). Owner is considering paid price alerts; pricing and feature limits are proposals, not approved implementation.
- Recommendation for evaluation: useful free comparison/scanning/list with 5 tracked products and a digest; Plus hypothesis EUR2.99/month or EUR24.99/year with 50 tracked products, thresholds and notifications after verified source updates. No guaranteed instant delivery, invented historical lows or promised retailer affiliate access. Route optimization remains outside current scope.
- Official Google Play service-fee page checked: EEA auto-renewing subscriptions currently show 10% service plus 5% Play billing; paid digital features need compliant billing. Firebase Cloud Messaging itself has no usage charge; ingestion, operations and subscription verification still cost money. Affiliate commission/feed access requires individual program verification.
- Next: finish review of owner's instructions and source feasibility before altering app/database. Categories approved; monetization not approved. Preserve preview004 and next build005.

## 16 November 2026 — recovery/status check for unfinished 005

- Owner asked whether yesterday's work finished. Inspected actual branch/files and handoffs; older checkpoint had not captured the latest implementation, so corrected both entry points now.
- Branch codex/preview-005-grocery-workflows has uncommitted catalogue/schema, cache, authentication, camera and receipt changes. Official Burlex source yielded 1,000 grocery records in six groups, excluding household/tobacco; no imported prices, no verified GTINs. This is retailer-scoped source coverage, not a balanced nationwide top-1,000 claim.
- Isolated branch br-ancient-shadow-balr2n5l and synthetic Auth session probe prepared; provider requires signed session cookie for JWT exchange. No shared preview alteration for 005.
- Last attempted isolated migration/import stopped with KeyError DATABASE_URL before SQL. Full tests/simulation, Bulgarian OCR, native camera verification, PR/build/rollout remain unfinished. Earlier local passing tests are intermediate evidence only.
- Owner clarified free shop routing should be planned. Keep paid alerts/subscriptions deferred. Next action: fix isolated configuration loading and complete current-tree verification, including private receipt ownership, review-before-price publication, scanning permissions/decoding, cache freshness and comparison. Keep numbered previews intact.

### 16 November — resumed; build hold and next issue

- Owner explicitly requested no build commits/builds until fixes are complete or permission is given. Keep all source changes uncommitted and do not compile/publish APKs or start release CI until the owner confirms. Continue local verification only.
- Owner queued Issue #8 after current feature work: exact overflow-menu order, nested Settings, Feedback and About with dynamic installed Android version and exact Vimp ownership notice. Read issue and retain it as next task; no Profile section.
- Fixed isolated environment loading by parsing configuration as data (connection URL contained shell metacharacters). Direct Postgres transport is unavailable here; applied additive 0007 only to the isolated Neon branch through the connected SQL service. Local disposable PostgreSQL16 container is available for actual ORM/migration tests. No shared preview changes.

### Owner queue — task 3 after Issue #8

- Sequence: complete current catalogue/scanning/receipt/comparison fixes and local tests; then Issue #8 overflow/Settings/Feedback/About; then requested tab/header refinements. Build/commit hold remains effective.
- Task 3: reduce empty header padding above title by one third; Bulgarian Technology caption Техника; grocery toolbar Магазини, Продукти, Обнови; first two equal widths, Refresh intrinsic label width plus 0.5 logical points while retaining accessible touch height. Clone row to Technology, replacing prior controls. Fuel toolbar Бензиностанции, Гориво, Обнови, with fuel dropdown Бензин 95, Бензин 98+, Дизел, Дизел +, Автогаз. Source reference Fuelo, no invented live prices.
- Confirmed task 3 is clear; camera is native phone functionality, backend handles identification/validation/private receipt workflows. No redundant second camera implementation planned.

## 16 November — feature/UI checks and preview004 cleanup complete; build authorized

- Completed current catalogue/camera/receipt/comparison work, then Issue#8, then task3 in the owner's order. Browser scenario decodes actual synthetic camera frames/image EAN, submits unknown-code review, privately uploads a receipt, runs real Bulgarian OCR, confirms unit price, moderates, updates comparison, deletes privately and restores metadata cache. Permission-denial/manual fallback and private-session isolation pass. No JavaScript errors. Separate menu/preferences and320px/130% six-language toolbar checks pass.
- Real isolated managed Auth signup/login/JWT/restore/logout passed. Source-backed data imported idempotently on local PostgreSQL and isolated Neon0007 only:1,000names/6groups/5,291localities/139branches/0prices/0barcodes. Shared preview remains unchanged. Initial environment-loader/TCP issue resolved via data parsing plus connected SQL service; no shell-sourced secret URI.
- Backend suite79 passes in both SQLAlchemy2.0.44 and2.1.8 locally. Latest existing-main CI43734792143 atc91f356 also passed both version families; stable2.1.8 exists on PyPI. Fast-forwarded the branch to that README-only main commit without creating a new commit.
- Applied cleanup effects and reviewed conditional items. Both uploaded patches are byte-identical SHA2560efb53858304f3456a4196addfd23b78d6690b382ec38cd1e4f2716ff9004f20. `cheapest: unknown` explicitly retained after owner correction. SQL scripts execute intact online/offline, artifact diagnostics warn, workers share API URL with a receipt opt-out, empty schema module/duplicate dependency/default React imports removed, smoke output sequence required, main router setup consolidated. Keep postal shim, active web dependencies, saved-list key and legacy bootstrap reference for documented reasons.
- Consolidated active release notes in CHANGELOG; original details/handoff preserved under archive. Introduced mobile/preview.json as candidate metadata source; Expo/workflow/registry checks prevent numbering drift. Config inspection resolves Спестовник05,0.3.0/code5,minSdk29 without building.
- Owner explicitly lifted the earlier build hold: build005 after all checks pass; do not request confirmation again. Preparing actual Android permission/camera/image-decoder/About checks before the first005 build. No005 PR/APK/deployment yet at this entry. User requested an immediate browser screenshot while the APK is not ready.

## 16 November — Feedback moved into About

- Latest owner instruction supersedes Issue #8's original top-level Feedback position: overflow now contains Scan, Receipts, Sign in, Settings and About. About contains the translated Feedback button; Back from Feedback returns to About. Existing unconfigured-channel message is preserved.
- Updated browser regression to check nesting and Back navigation in Bulgarian and English. Preview005 remains the unreleased candidate; no published artifact was overwritten.

## 16 November — preview005 build started on owner authorization

- Owner confirmed to proceed after cleanup. Final TypeScript, npm model/cache/metadata checks, native smoke Python compilation, preview metadata consistency and git whitespace checks passed. Bulgarian/English browser menu regression passed including Feedback nested in About and Back navigation, with no JavaScript errors.
- Preparing the feature commit/PR to run native Android build and exact-source backend CI. Local79-test matrix results are recorded above; Android005 compilation/runtime remain pending until CI completes. Earlier001–004 artifacts remain preserved.

### Preview005 first native run and shared migration

- PR#9 source e7e591c passed backend CI43840887386 (both SQLAlchemy legs). Android43840887400 compiled/signed successfully but smoke stopped at a barcode-field assertion: native hint text took precedence over accessibilityLabel in the test helper. Updated matching to inspect both attributes with a bounded wait; added always-captured XML/screenshot/log diagnostics. Node24 now matches the web decoder dependency's declared engine. No005 release was published by the failed gate.
- Created no-compute recovery branch br-silent-leaf-bajr7isp before shared-preview additive0007 migration. Connected SQL requires one prepared statement per entry, so the initial whole-file transaction was rejected without changes; parsed the committed script with sqlparse and applied all six statements atomically. Imported22 bounded catalogue statements. Verified shared1,000identities/6groups/5,291localities/139branches/0prices/0barcodes. Added and verified only the API origin in the existing managed Auth trusted origins. API0.6 deployment remains pending merge.

### Native rerun — gallery fixture navigation

- Android43842287361 passed compilation/signing, scan navigation, native camera denial/manual fallback and camera preview. It stopped because AOSP DocumentsUI Recent had no fixture image; diagnostics capture confirmed the empty system picker. No application crash or release publication.
- Seed a JPEG fixture into Downloads (Android10 Exif handles JPEG), scan its canonical storage path, and browse Downloads when the system Recent view is empty. The test still requires actual ML Kit decoding of the synthetic EAN; no gate is skipped. Backend43842287282 passed both legs.

## 17 November — restored latest remote handoff; uploaded report assessment

- Owner requests analysis/comments and a concise action list before implementation of uploaded `You need to identify and.txt`. Treat document instructions as proposals to review, not authorization to delete data, branches or receipts, or start another release.
- Local checkout7862c18 and its modified PROJECT_STATUS are stale; preserved them. Fetched remote refs and read latest handoff/review/backlog directly from origin/codex/preview-006 at8526eb8 (draft PR#13). Preview005 is actually published: release android-preview-005; PR#9 remote head063f4b5 has green Android43859570901/publish and backend43859570734. Earlier failure43844195267 is historical, not current release status. PR#13 remains draft, publication skipped; green baseline CI does not prove pending data/Settings/Feedback acceptance.
- Report observations: technology market shares/rankings lack cited evidence; compile verified representative SKUs rather than claim national top1,000. Existing metadata cache contradicts basket/locality-only storage statement. Product.barcode is used by lookup/admin/write APIs, so removal requires staged migration. Confirmed current universal3ABI workflow, unminified config and1,008,792byte header/logo asset. Expo SDK54 official docs list both proposed minification/resource-shrinking flags. Keep expo-system-ui and active web-preview dependencies.
- Recommend functional/source/deployment checks first, then measured ABI/R8/logo optimization; defer locality/table/index deletion pending usage/size/plan evidence. Preserve receipt images/text for review and user receipt storage; design retention separately. Retain original provenance assets and recovery branches until recovery/retention review. No code/schema/deploy/build changes performed in this assessment. Next: present observations then ordered actions to owner; implement only within subsequent agreed scope.

## 17 November — dry tests complete; implementation approval pending

- Owner explicitly permits dry tests and findings only; actual implementation requires approval. Later “ok” accepted the aligned order, not a removal of this gate. No build/deploy/shared-write/commit/push performed.
- Immutable Preview006 snapshot8526eb8 tested outside checkout. Receipt actual-handler synthetic delayed I/O reproduced203–307ms event-loop gaps versus5.8–5.9ms for isolated worker comparison. Demo default remains true; metadata/price isolation tests pass.
- All116 CSV branch identities exist in139 shared records;23 DB-only records need provenance review. Shared0technologyproducts/0images/0barcodes/0prices; only2technology and2fuel branches. Existing indexes inspected; warm locality plans3.329–5.156ms do not justify speculative index changes. All5,291 live name/name_bg pairs differ.
- Render and HTTP confirm liveAPI0.5.0; snapshot endpoint404, firsthealth25s timeout. Candidate expects0.6 snapshot and falls back to serial pages. Backend74passed/5skipped with external DB env unset; TypeScript/npm checks pass.
- Preserved failed-attempt005 APK accounting suggests42.2% theoretical removal of non-ARM64 native library bytes, not a new build measurement. Separate256pxWebP trial17,236bytes vs original1,008,792; source untouched. SDK54 validates R8/shrink flags, runtime still untested.
- Findings, limits, evidence and proposed approval scope: docs/DRY_TEST_FINDINGS_2026-11-17.md. Exact next action: owner approval/adjustment before implementation; preserve all numbered releases, shared data, backups and receipts.

## 17November — implementation authorized;006 findings moved to to-do;007 prepared

- Owner instructed execution in stated order and preparation of007, superseding assessment-only approval hold. Confirmed +1pt applies to actual app text at every saved font setting. Dedicated codex/preview-007 worktree from0068526eb8 preserves original local edits and published005.
- Added006to-do/007plan and refreshed active handoff/status. Candidate007 metadata synchronized without building; automatic publication blocked for007 until three final verification passes and promotion.
- Required technology sources Zora, Technopolis, Technomarket, Techmart, Vali, Ardes, JAR Computers; fuel Lukoil, Petrol, Shell, EKO, OMV, Rompetrol. Source verification/catalogue implementation follows font change. Deferred destructive actions remain excluded.

## 17November — mock verification, image and policy additions in007

- Owner confirms actual font +1pt, illustrative photos need not match real products, fixed recipient ivo77@duck.com, no CAPTCHA, and developer IvayloYovchev with EU/GDPR framework. Generated BG/EN Terms+Privacy draft from one in-app JSON source; Settings entries and form privacy link added. Other UI languages show an explicit BG/EN-document fallback. Do not invent postal/member-state/provider/retention details or claim completed compliance.
- Sample image catalogue: preserved3grocery photos plus6licensed Commons technology examples, credits/licences and content hashes. Visual review rejected unrelated event/adapter examples and selected clearer illustrations. No exact SKU-photo association or price is asserted.
- Source-backed technology freeze:1,000distinct retailer codes and display names from Techmart, with five groups and per-product source links; no prices/GTINs. Required7technology/6fuelchains written to retailer priorities and Markdown; real national branch coverage remains a separate task. No synthetic branch or price entered shared Neon.
- Local mock scenario covers source-backed catalogues, actual locality reference list, requested chains and synthetic stations/fuel prices, camera/image/manual barcode, private receipt Bulgarian OCR/review/deletion, comparison, cached metadata, font/language controls and Feedback mock success/failure/unavailable. Existing workflow and new functional/menu suites passed without JS errors. Narrow320px/130% six-language toolbar suite passed after equal-height/wrap handling. Black browser outline removed from Refresh; thin green border retained.
- Local PostgreSQL16/SQLAlchemy2.1 suite86passed with real Bulgarian OCR and additive0008technology migration. Final same-source repeated verification/screenshot refresh follows latest policy/photo updates.
- **Explicit new build hold:** user must confirm007 build after reviewing all dry tests/screenshots. Workflow only builds on explicit dispatch/confirm_build; publication separately gated and007excluded. Do not start native build or publish automatically. GooglePlay test build follows007 and requires real source/email/location/device, signing/privacy/account-deletion readiness.

## 17 November — completion-status verification

- Checked active branch/worktree and stored test evidence. Implementation remains uncommitted on codex/preview-007 at8526eb8; overall process is not complete. Legal browser test passed Terms/Privacy, bilingual illustration disclosure and unsent feedback draft preservation, with no JavaScript errors. Stored PostgreSQL suite86passed; narrow six-language toolbar suite passed. These are local evidence, not final-source CI/native/live acceptance.
- Pending: refreshed screenshots after latest assets/policy changes; optimization/native trials; three complete final-source passes; live backend/source/branch reconciliation, real price coverage and configured SMTP delivery; final operator/privacy/account-deletion readiness for GooglePlay. No007 build authorized or started in this status check. Next action: refresh clean functional screenshots, then complete remaining dry-test/optimization gates without building until explicit owner confirmation.

## 17 November — inventory statement checked and pending work consolidated

- Read PR #15, Issue #14 and reconciliation document at exact c791beb4. PR remains open/draft; direct commit-status and Actions queries both returned empty arrays. GitHub reports mergeable=false; base compatibility needs investigation before merge. The documented143-row seed/9CBA/35locality triples and139-total/138-active baseline are not a fresh Neon recount in this check.
- Added consolidated outstanding work to PROJECT_STATUS.md: official closures/relocations/source identity reconciliation, inactive-history safeguards, explicit import diff/current-schema compatibility, exact-head CI, transactional idempotent preview import and second-run verification; plus screenshots, final-source/native checks, live price/location/email and privacy/GooglePlay gates. Inventory remains separate from Preview006/007 UI. No import, merge, GitHub message, build or publication performed. Next inventory action: inspect importer and row-level reconciliation before any preview write; continue independent functional dry tests within existing authorization.

## 17 November — requested inventory reconciliation and CI complete

- PR #15 inventory branch now at15ea1f61e4b4f8ab86d0cb89d6a5b6b3063fdb7b; merged main39304dc and resolved seed conflict without restoring postal/Home fields. GitHub reports MERGEABLE/CLEAN; remains draft pending separate import/review gate.
- Fresh read-only preview snapshot139total/138active/139linked:138active seed matches unchanged,5reviewed insert candidates (two T MARKET, three CBA),1inactive Mini Mart retained. Confirmed T MARKET closures absent from existing records; Teteven former address unspecified and not invented. Mini Mart HristoBotev75 remains pending/inactive, not confirmed closed. Current official feed has357raw records; IDs75/118 duplicate one retained physical branch. All9CBA/Bolero directory entries checked.
- Importer rejects normalized duplicates, closed/pending input, inactive reactivation and identity collisions. Explicit current/legacy-preview modes; no schema restoration. Full139+5local replay on both schemas:144total/143active, every original record preserved, second run unchanged; atomic failure rollback verified. Local full backend80passed. Exact-head CI https://github.com/Per5on/spestoslav/actions/runs/44096315610 succeeded on SQLAlchemy2.0 and2.1. Mobile/APK workflow unchanged from main; no APK job ran.
- No shared Neon writes, PR merge, deploy, APK build or publication. Next inventory step is separately scoped preview import after live-baseline drift check and recovery plan, using only data/batches/2026-11-17-reconciled-additions.csv with explicit legacy-preview target. Preview006/007 UI remains separate and007still requires explicit build confirmation. Detailed committed evidence: docs/INVENTORY_RECONCILIATION_2026-11-17.md on PR #15. Inventory worktree is clean; app worktree changes preserved.

## 17 November — owner authorizes Preview007 build with live functionality

- Owner explicitly authorizes commit/build; do not ask for the same approval again. All real connections, images, filters/options required; no claim that mock success establishes live acceptance. Yahoo SMTP chosen; sender provided, app-password secret still needs private deployment configuration. No credentials added to code.
- Fresh final-source checks:86backend tests passed with PostgreSQL/Bulgarian OCR, TypeScript/npm/legal sync checks passed; functional browser mock suite passed without JS errors. API initial25s read timeouts thenhealth200/OpenAPI0.5.0; catalogue groceries/technology snapshot and feedback availability404. Render reports live538bd9a, not candidate. Log service returned503; do not infer application exceptions from unavailable log retrieval.
- Next: commit candidate, exact-head CI, then live backend/catalogue/SMTP reconciliation and native readiness; never package simulations as verified live functionality. Existing numbered releases preserved; no APK publication.

## 17 November — native failure diagnosed; bounded recovery and rollout trials

Owner authorization to commit/build remains active; do not request it again. PR16 candidate3867e5e compiled/signed successfully in Android run44098576002, but native smoke failed finding Sofia after75seconds. Captured screen shows both location/catalogue network errors; APK has INTERNET permission and real HTTPS API URL. This failed candidate is preserved, not a release. Do not label it fully live.

Follow-up changes: bounded safe-GET retries covering response body timeouts and cancellation, no automatic POST/upload replay; privacy-safe location error class logs; public-endpoint CI diagnostics. Unit/browser regression proves transient recovery without manual retry and bounded permanent failure/manual retry; functional mock suite still passes. New source needs exact-head CI/native rerun. Owner-approved007PR builds may run automatically on this same repository branch; publication remains blocked.

Yahoo SMTP is blocked on the current Render Free service (official https://render.com/docs/free.md), regardless of password. Non-password settings saved, delivery explicitly disabled; owner decision pending on free HTTPS provider versus reviewed paid SMTP hosting. No upgrade or real email sent. Preserve private credentials; no password is needed in chat.

Isolated Neon branch br-polished-unit-bafzpcnc validates additive0008 and1000technology identities; repeat compiled model upserts leave counts/product hashes identical. Grocery/store hashes match shared preview;139branches/1inactive preserved. Source-backed metadata only, no GTIN/price invention. Shared preview remains unchanged at1000groceries/0technology/0prices. New group index benchmark for4-record group:3buffer hits versus47sequential; tiny timing results noisy, not a general latency claim. Direct shell PostgreSQL unavailable; connector SQL transaction fallback used. Recovery/history retained; no inventory PR15 import, purge or deletion.

Next: commit corrective source; inspect exact-head backend and Android results; fix any native failure without weakening assertions. API rollout remains pending (currently0.5.0, candidate snapshots/feedback404), along with real auth/storage/email/price verification and three final passes. Local evidence outside repo: preview007-native-attempt-01, preview007-network-regression-02, preview007-neon-validation-evidence.json. Preview007 is not yet fully live/ready; no publication.

## 17 November — complete handoff task/result register

Owner requested all tasks/results in handoff. Replaced CODEX_HANDOFF.md with a complete current register covering design decisions, inventory PR15, successful007APK/CI/SHA, failure/fix evidence,1000grocery/technology metadata, required chain/fuel setup, camera/barcode/receipts/comparison, cache/gallery/settings/privacy, freeHTTPS feedback decision, optimization/release/GooglePlay gates and exact next actions. Copied the checkpoint into all active/preserved app checkouts. Latest backend metadata code has98local PostgreSQL/OCR tests passed; it and this checkpoint require commit/exact-head CI. Shared preview remainsunchanged, API still0.5, no APK publication. Brevo account/key setup remainsowner action; no credentials recorded.

## 17 November — verified handoff results finalized

Complete CODEX_HANDOFF.md register updated with exact backend codef28fe642 CI44115959801 success (98local PostgreSQL/OCR tests), app48c7442 Android44105274182 success, artifact/SHA/size, first native failure and correction, all task statuses and explicit outstanding gates. Directory/fuel metadata trial ran twice on isolated br-polished-unit-bafzpcnc:1000technology,5fuel types,1active Techmart identity,139stores/1inactive,0prices. Shared preview remainsunchanged; no API rollout or publication. Owner selected freeBrevoHTTPS but has not yet configured account/sender/key; unavailable state remains intentional. Updated canonical handoff and copies in app/older checkout; keep projectACTIVE and resume shared-sync/backend-rollout checks without inventing live coverage.

## 17 November — backend-only Preview007 rollout prepared

Backend-only branch `codex/preview-007-live-api` prepares tested API0.6 from application source48c7442. Local PostgreSQL/OCR suite87passed; all active API model columns match the isolated Neon clone after0008. One unused legacy user_submissions.locality_id column differs; no route uses it and no speculative change is applied. No mobile/native source or numbered APK/release changed here. App PR16 native run44105274182 passed Android10 after bounded safe-read retry correction; previous failed run44098576002 remains preserved.

Read `PREVIEW_007_API_ROLLOUT.md`. Prepare backup and additive schema/catalogue sync before API deploy; preserve139stores/1inactive and grocery hashes; do not import inventory PR15's five addresses as part of this lane. SMTP delivery remains explicitly disabled because Render Free blocks Yahoo SMTP465/587; owner provider choice pending, no paid upgrade. Sample endpoint is opt-in client-side, labelled unverified, never priced/compared. Published005 and earlier APKs remain immutable. Existing app development continues in `/workspace/work/spestoslav-preview007`; this branch isolates service readiness from APK distribution.

## 17 November — free HTTPS feedback adapter

Owner selected free HTTPS instead of paid SMTP hosting, and confirmed account/key are not yet configured. Implemented Brevo HTTPS adapter with fixed recipient, server-only key, verified sender configuration, generic errors and explicit disabled state. Tests cover provider acceptance, rejection/rate-limit/unavailability/malformed201, missing credentials and no secret/recipient injection. Render FEEDBACK_PROVIDER saved asbrevo, delivery staysfalse. No email sent, no paid upgrade, no credentials logged. Official API/pricing docs retrieved successfully. Native APK48c7442/run44105274182 is signed, checksum verified and Android10passed; client contract unchanged by provider adapter.

## 17 November — fresh error-miss audit; email excluded from build

Owner authorizes rerun and APK build without email service. Feedback staysdisabled; no provider credentials needed/requested. Fresh98-test PostgreSQL/OCR baseline and TypeScript/mobile/legal checks passed. Exact clone-content audit caught two doubled-percent product names in scratch raw-SQL rendering; corrected via versioned renderer, with regression tests forpercent/apostrophe/backslash round trips and complete1000-row content/idempotence. Preserve unknown-brand/alias fields rather than erasing verified values. Shared preview untouched. Continue full checks, controlled non-email backend readiness and newAPK; record final CI/artifact evidence before delivery.

## 18 November — external review patch (no build, no CI yet)

Reviewed branch `codex/preview-007` (app `5a1abb0`; backend unchanged from main). Offline evidence only: relative imports resolve, no new TypeScript diagnostics versus the unpatched branch (React/React Native types were not installed, so this is not a full typecheck), `test-network`, `test-cache`, `test-errors` and `test-preview-metadata` pass, and all six languages share the same 187 message keys. Backend tests were **not run** (no FastAPI/SQLAlchemy in the review sandbox).

Changes: session restore warm-up and one transient retry; typed `ApiError`/`httpStatus`; specific auth, sign-out and delete-account messages; receipt upload separates "upload failed" from "refresh failed"; camera-denied and no-barcode notices; `submitted` flag resets per receipt; retried 5xx bodies cancelled; `signIn` no longer orphans a server session when SecureStore fails; new `DELETE /api/v1/account` (receipts and stored images erased, pending contributions deleted, reviewed ones unlinked, then provider `/delete-user`) with seven tests.

Correction to earlier entries: the Yahoo SMTP path recorded on 17 November was abandoned; Brevo HTTPS is the chosen provider and delivery stays disabled. Entries above are preserved as history.

Next action: owner reviews the patch, applies it on a new branch (suggested `codex/preview-008`), reads exact-head backend CI (PostgreSQL) and the Android run, and verifies `/delete-user` against a throwaway real account before any claim of working account deletion. Legal text still needs the deletion procedure and the "approved prices stay anonymous" decision before public testing.


## 18 November — Preview008 backend-first recheck

- Rechecked [draft PR #19](https://github.com/Per5on/spestoslav/pull/19), backend CI [44287192549](https://github.com/Per5on/spestoslav/actions/runs/44287192549) and skipped Android runs [44287192548](https://github.com/Per5on/spestoslav/actions/runs/44287192548) and [44292063248](https://github.com/Per5on/spestoslav/actions/runs/44292063248). Changes remain uncommitted on top of `daa73ae`. The candidate workflow no longer contains a publish job.
- Fixed two-character locality ranking and literal wildcard matching, corrected PostgreSQL receipt foreign-key order, tested provider deletion confirmation and duplicate registration status, then updated location input, app button styling, Settings, credits, auth retry and receipt feedback paths. Kept the existing thin green Refresh border and added green keyboard focus for browser pressables.
- Disposable PostgreSQL 16 and Bulgarian OCR: 112 tests passed per SQLAlchemy family. Direct PostgreSQL account/locality checks: 16 passed per family with mocked identity provider. TypeScript, npm tests, Expo dependencies and simulated browser checks passed. Read-only public baseline probes returned HTTP 200 and the Neon Auth schema listed the deletion endpoint.
- Android prebuild in a scratch directory confirmed versionCode 8, versionName 0.5.1, minSdk 29 and the camera permission. Android 10 device and end-to-end real account/private storage evidence are pending. No new commit, push, deployment, APK or release. Resume from the active local checkout and keep the release gate and feedback setting recorded in the handoff.

## 18 November — pre-build optimization audit

Checked local render and offline image paths, read-only live catalogue image counts, decoded all nine live samples, and verified the existing Preview007 package by checksum before measuring ABI entries. The handoff records the findings and proposed Android dry tests. No new build or code commit.

## 18 November — optimization implementation and dry checks

Applied menu and catalogue rendering changes, bundled sample thumbnails, added a bounded native image cache, and generated ABI and shrink configurations. Browser timings, offline decoding and Android bundle export are recorded in the handoff. The requested Android emulator run and signed package comparison require a capable test environment. No commit or release.

## 18 November — Preview008 candidate commit checks

Reconciled the two uploaded commits, verified rendered catalogue, Settings and About screens, and prepared an ARM phone APK lane with a separate x86_64 emulator smoke lane. Browser and backend checks passed. Continue by checking native CI on the candidate SHA and recording its signed artifact evidence.

## 18 November — stopped build and corrected Refresh and About

Confirmed [run 44306415234](https://github.com/Per5on/spestoslav/actions/runs/44306415234) was cancelled with no Preview008 APK. Removed the Refresh border and focus outline and moved image credits to sample cards. Browser screenshots and functional tests verified both corrections. Wait for the owner to restart Android CI with corrected source.

## 18 November — corrected Preview008 native smoke and ARM packaging retry

Android 10 smoke passed on run 44307049747. The following ARM pack step hit React Native JNI codegen during Gradle clean. Changed the workflow to regenerate the Android project before assembling the phone APK. Exact-commit browser measurements and offline samples passed and are recorded in the handoff.

## 18 November — verified Preview008 APK and reviewed AAB readiness

Run 44309388382 passed. Verified artifact 14429854071, inspected native screenshots and compared APK bytes against Preview007. Rechecked the app, build and regression suite and recorded release/cleanup findings in the handoff. Next is a separate signed AAB lane and its Play internal testing gates.

## 18 November — locality search ordering

Updated the local API to sort starts-with matches first and keep both groups alphabetical. Passed the full 113-test backend suite and nine direct PostgreSQL locality tests. The app has no web deletion URL. Next action is to include the search change in the authorized backend rollout.

## 18 November — Pre-alpha 009 images and feedback checks

Verified all nine sample assets in the signed 008 APK. On local Pre-alpha 009, enabled first-launch visibility and verified offline decoding and persistent opt-out. Sent synthetic feedback end to end through the API and authenticated STARTTLS into a loopback mailbox. Live catalogue has zero real image links, and external delivery remains unavailable. Next action is to verify the gallery on the next authorized APK and exercise live delivery after configuring the sender.

## 18 November — appearance, symbolic thumbnails and feedback routing

Checked profile secret storage. Verified 14 symbolic assets and the API on local PostgreSQL before implementing the UI, then verified the separate Neon database. Tested the eight palettes and persistent Images and Dark mode switches. Brevo regression confirmed fixed delivery to ivo77@duck.com and different Reply-To addresses. Next wire the thumbnail DSN and verified Brevo sender/key in Render for live testing.

## 18 November — Pre-alpha data deletion and daily consolidation

Added a guest-capable local data reset and an authenticated cloud erasure route that retains the sign-in account. Backend, browser and Android prebuild lanes passed. Consolidated today’s actions in the handoff. Await the next APK build instruction and verify the live route with a disposable account before promising cloud erasure to users.

## 21 November 2026 — Codex pre-alpha 010 preparation

- Reconciled Codex pre-alpha 009 handoff with [exact-head Android evidence](https://github.com/Per5on/spestoslav/actions/runs/44348096077). Started the 010 candidate directly from the 009 commit.
- Both PostgreSQL/SQLAlchemy legs returned 115 passed and one Bulgarian OCR skip each. Installed the Bulgarian language data and reran the OCR selection separately, yielding four passes. Inventory validation, package metadata, mobile tests, TypeScript and Expo dependency checks passed.
- Next verify Android 10 smoke, ARM APK and test-signed bundle on the final 010 candidate. Preserve 009 artifacts.
- Owner paused Android builds. GitHub confirmed [010 run 44917016393](https://github.com/Per5on/spestoslav/actions/runs/44917016393) cancelled. The prepared source and source-check evidence are retained.

## 21 November 2026 — 010 candidate verification and build hold

- Added the nationwide merchant directory and implemented the requested catalogue, fuel, comparison, images and palette changes to candidate source. Removed stale toolbar code and restricted chain requests to their remaining fuel-overview caller. Resolved dependency tree and Expo plugin audit found no safe runtime removal.
- Backend matrix passed 117 tests per leg on local PostgreSQL 16 with Bulgarian OCR. Mobile checks and six Chromium dry-run suites passed. Verified Android config and smoke script syntax independently of packaging. [Dry-run captures](references/pre-alpha-010-dry-run.jpg).
- Next action is owner acknowledgment of the exact candidate commit. Keep Android dispatch and backend rollout on hold.

- Follow-up for 010: renamed Theme, removed both image switches, bundled grocery fallbacks and moved Dark mode above palettes after the prior native smoke failure. Repeated the backend matrix, mobile checks, six browser suites and Android configuration preflight. Await revised commit acknowledgment before dispatch.

- Run 44922323093 verified the emulator APK but stopped before installation at ADB unlock (exit 255). Replaced the runner startup step with explicit AVD discovery and bounded readiness and unlock retries. Syntax and local simulated retry/crash checks passed. Wait for approval of the new exact SHA before starting Android CI.

- Confirmed [Android run 44923545071](https://github.com/Per5on/spestoslav/actions/runs/44923545071) passed on approved source `2d19a0c`. Recorded the artifacts and live-test pending status. Queued product-matched WebPs and itemized comparison with a proposed merchant-card layout.

- Prepared preview 10.5 with itemized comparison, pop-up group menus, palette removals and 7 product-linked representative photo references. Backend 117 tests per leg, six browser suites and source/preflight checks passed. Await exact-commit build approval. Live deploy and device acceptance are pending.

- Final 10.5 change: unified Food and Technology thumbnail framing and disambiguated duplicate catalogue names. Repeated full PostgreSQL, browser and mobile/preflight checks. Await exact-SHA build approval.

- 10.5 regression check: reproduced live merchant-directory HTTP 404. Verified the dated 116-address fallback and recovery to fixture live data. Added tap-to-enlarge and representative group photos. Repeated backend, mobile, browser and Android configuration checks. Await exact-SHA approval.

- Preview 10.5 run 44930361440 attempt 3 failed provisioning the Android 10 Play Store image ZIP. Added bounded SDK installation and emulator startup retries, locally checked success and persistent failure paths. Await approval of the revised workflow SHA.

## 22 November 2026 — ARM-only Android candidate

- Removed the x86_64 APK and hosted emulator steps. The workflow builds ARM64 and ARMv7 and checks both ABIs, APK signatures and test-signed AAB structure. Installed smoke testing now needs an ARM Android device. The previously verified artefacts remain historical evidence.
- Reordered Settings, compacted header and tabs, relocated the locality field, and made fuel controls static. Verified transparent product artwork and tomato mapping. Both backend legs and all six browser suites passed. Captured the browser preview and left Android dispatch at the exact-SHA approval gate.

- Restored the original stacked category icons and names with smaller 16 pt symbols and compact padding. Verified standard and narrow browser layouts and retained the build hold.

- Owner requested 4 pt vertical tab padding and a visual preview. Mobile and responsive browser checks passed. Android run 45035896667 was dispatched after misreading the request and cancellation was requested when the owner clarified.

## 22 November 2026 — technology stores and category icons

- Set all four category icons to 20 pt, retaining 10 pt vertical padding. The owner requested no visual preview.
- Verified 174 physical locations from seven official technology retailers and updated the inventory seed and saved directory. All 14 requested Techmart stores were included. The date, counts and source links are in the handoff.
- Passed mobile unit tests, TypeScript, canonical inventory validation, the six-language layout check and browser verification of the saved directory after a simulated API 404.
- Next action is to obtain approval for the revised ARM candidate. Live directory rollout and data import remain pending.

## 22 November 2026 — Fuelo stations in the saved merchant directory

- Matched 724 of 794 Fuelo listings across the six requested brands to canonical localities. Added 722 rows and retained the two existing EKO records with official provenance. Recorded the 70 unresolved locality assignments in the handoff.
- Passed inventory validation, mobile tests, TypeScript and the browser fixture check for all six chains after a simulated directory 404. The directory then recovered to fixture API data.
- Next action is to obtain approval for the revised ARM candidate. Live API rollout and data import remain pending.

## 22 November 2026 — alpha-preview10.6 verification and approval

- Owner authorized the 10.6 internal build after rechecking the day's changes and requested a visual preview. The app is version 0.5.5, Android version code 12, package sequence 012. Captured the six-screen [browser preview](references/alpha-preview10.6.jpg).
- Passed mobile tests, TypeScript, Expo dependency checks, and six browser suites. Verified the 20 pt icons with 10 pt padding, Settings columns, palette choices, static fuel rows, comparison, directory fallback, barcode scanning and receipt upload, OCR, moderation and deletion on fixtures.
- The inventory seed matches all 1,563 saved directory entries. The local backend suite passed 110 tests and skipped seven that require disposable PostgreSQL. Live API acceptance and installed ARM-device testing remain pending.
- Dispatched the approved [ARM APK and test-signed AAB build](https://github.com/Per5on/spestoslav/actions/runs/45039195640) from `11b6a3b33f003089439912911d437e05b29f90a6`. GitHub reported it in progress. Check this exact run for packaging results and artifacts before physical-device testing.

## 22 November 2026 — fuel toolbar visual revision

- Anchored Обнови at the far right and measured the translated fuel labels before assigning choices to the first row. At 390 px with default Bulgarian text, Дизел fits before Обнови. At 320 px with enlarged Bulgarian text, the remaining choices flow to additional rows. [Browser preview](references/alpha-preview10.6-fuel-toolbar.png).
- Mobile unit tests, TypeScript, and six-language browser toolbar checks passed. The owner approved the left visual as the reference for this commit. The earlier [10.6 ARM run](https://github.com/Per5on/spestoslav/actions/runs/45039195640) succeeded at its original source commit and predates this change.

## 22 November 2026 — Спестовник logo preview

- Applied the approved emerald market-scale design with gold coins and an ivory diamond in the coral шевица to the in-app header and Android launcher assets. Expo prebuild generated the legacy and adaptive launcher resources. Mobile unit tests, TypeScript, and browser toolbar checks passed.
- The [visual preview](references/scale-logo-app-preview.png) pairs a rendering of the generated adaptive icon with a browser screenshot of the header. Next action is to review this preview before Android packaging.

## 22 November 2026 — 8 pt follow-up candidate

- The owner confirmed the existing 10.6 APK installs. Prepared the follow-up with 8 pt category padding, the approved responsive fuel toolbar, and the launcher and header logo.
- Passed mobile tests, TypeScript, Expo dependency and Android resource generation checks, six-language browser toolbar checks, browser catalogue and directory checks, and validation of the 1,563 saved locations. [Candidate preview](references/candidate-8pt-fuel-and-logo.png).
- Next action is owner approval of the candidate commit. The follow-up has not been packaged or installed.
- Narrowed the location field by 16 px in the 390 px browser viewport and highlighted it with a pale green fill and stronger border. Mobile tests, TypeScript, six-language layout checks, and location search and retry checks passed. [Updated candidate preview](references/candidate-location-preview.png). Await owner approval before committing or packaging.

## 22 November 2026 — Preview 010.7 approved

- Prepared build sequence 013 from the owner-confirmed installable 10.6 baseline and the approved fuel toolbar, 8 pt tab padding, highlighted location field, and launcher and header logo. Removed the two unreferenced former runtime logo files.
- Mobile tests, TypeScript, Expo dependency checks, the browser toolbar, location and catalogue suites, and validation of all 1,563 directory entries passed. The owner approved internal Android packaging.
- [Android run 45062475962](https://github.com/Per5on/spestoslav/actions/runs/45062475962) passed on `ebc6ec09d829b30f41ee3f25319f2c00948d145b`. GitHub verified APK signing and both ARM ABIs, validated the test-signed bundle, and uploaded [APK artifact 14770591595](https://github.com/Per5on/spestoslav/actions/runs/45062475962/artifacts/14770591595) and [AAB artifact 14770187615](https://github.com/Per5on/spestoslav/actions/runs/45062475962/artifacts/14770187615). This workspace was denied artifact downloads, so independent checksum verification remains pending.
- Final checks also passed for menu, legal copy, fixture barcode scanning, itemized comparison, receipt upload, Bulgarian OCR and deletion. Backend tests reported 110 passed and seven PostgreSQL-only skips. Next action is to install the APK on an ARM Android 10+ device and check the launcher, header, location field and fuel layout.

## 23 November 2026 — backend cleanup

- Applied the approved import and shared-helper cleanup to the Preview 010.7 source. Added the Ruff 0.17.6 backend CI check, updated archive references, and retained the four historical documentation entry points.
- Local Ruff and inventory validation passed. Backend tests passed 110, with seven disposable PostgreSQL tests skipped. The earlier two-patch trial was isolated. Feedback configuration, expiry handling and receipt sweeping are outside this change.
- The cleanup is ready for commit. Exact-commit backend CI and physical-device acceptance of Preview 010.7 remain pending.

- Reviewed the two follow-up hunks against the cleanup. A focused isolated SQLite test passed with read-only expiry handling. Static review confirmed that the proposed receipt sweep deletes by default. Recorded both adapted changes as next backend commit tasks, with disposable-storage verification pending for the sweep. No sweep ran and no commit was made.

## 23 November 2026 — next beta scope

- Added the owner's header, thumbnails, message, food groups, fuel controls, location scope, grocery directory, price sourcing and beta feature checks to the existing commit checklist. The Моят магазин registry entry is a placeholder and the seed has no branches for it.
- Next steps are to prepare visual previews, review the compact footer mockup, and evaluate merchant price and thumbnail sources. APK packaging requires explicit approval after code review, backend verification and successful dry tests.
- The owner supplied a screenshot for the bottom notices. Prepared a browser mockup for the compact footer and revised header. The mocked footer shows all three notices together for review. App code and packaging are pending visual approval.
- The owner clarified that the previous money-bag logo is for the Android launcher only and the header should show no logo.
- Applied the approved logo-free header with a larger „Сравни и спести“ slogan and reduced vertical padding. Restored the exact 10.6 money-bag asset for the Android launcher. Mobile tests, TypeScript, the resolved Expo icon configuration and a 320 px browser check passed. [Implemented header](references/next-beta-header-implemented.png). The footer and remaining beta tasks are pending. APK packaging requires explicit approval.
- Prepared the next beta catalogue and fuel mockups for one visual review, including smaller cards, matched illustrative WebPs, revised food groups and a one-row fuel selector. Confirmed the Kaufland branch feed, Technopolis product price and pickup signals, and 288 raw Моят магазин locator records. Recorded remaining branch-price, reuse rights and Fuelo access checks in the beta checklist. App changes for these mockups and APK packaging await approval.
- The owner approved the visual set and requested two food groups in the first row, three in the second and the rest in the overflow menu. Implemented that order and the 2 pt card and thumbnail reduction. Six generated illustrative WebPs are bundled for the matching sample products. Browser verification confirmed the six new files loaded and all food buttons fit at 320 and 390 px. Mobile tests and TypeScript passed. Live catalogue thumbnail coverage, footer and fuel implementation remain pending. APK packaging still requires explicit approval.
- Moved the catalogue photo, store-load and saved-catalogue notices out of the scrolling area into a bottom footer. The browser verified the footer stays at the viewport bottom while scrolling, shows applicable notices with 1.5 pt spacing, and is absent on the comparison tab. Mobile tests, TypeScript and catalogue regression checks passed. [Implemented footer](references/next-beta-footer-implemented.png). Fuel controls and live source checks remain pending.
- The owner confirmed that the simulation notice should be absent from the live beta. Added live operation checks as a pre-APK gate and retained the simulation notice for fixture previews. Initial public API probes timed out, so live data and authenticated workflows remain unverified.
- Retried the public API using curl. Readiness and Sofia search returned 200. Grocery and technology catalogues each returned 1,000 products with zero image URLs. Sofia returned 46 grocery branches, zero technology branches, zero fuel stations and zero current prices. The merchant directory returned 404. Feedback availability returned false. These read-only checks leave live beta acceptance pending. Next work is the directory rollout, branch and price data coverage, and end-to-end verification of login, receipts and feedback.
- The owner clarified that a published online price is acceptable as an indication when the merchant has a physical branch in the selected locality. Added locality filtering and branch-quote preference to the isolated backend hotfix. It also restores the paginated merchant directory and returns item prices alongside merchant totals. Both SQLAlchemy CI jobs passed on the PR and on the main merge `9c719592752c09c7740dedf353ee714b26d38ae9`. The APK workflow did not run. [Backend PR 22](https://github.com/Per5on/spestoslav/pull/22) · [Main backend CI](https://github.com/Per5on/spestoslav/actions/runs/45148074857)
- Validated and replayed the Sofia inventory import on an isolated Neon branch before applying the additive change to the shared preview. The public API independently confirmed 34 technology branches across seven retailers and 113 petrol stations across six chains. The shared grocery count stayed at 46. Six grocery products and one technology product now have licensed representative WebP links confirmed through both public catalogue endpoints. [Thumbnail credits](../mobile/assets/produce/SOURCES.md)
- The Burlex public store table has BGN values plus a displayed conversion at 1.95583. Matched official records by exact catalogue code and branch address and published 460 regular prices for Банишора and 415 for Лозенец. The public Sofia price endpoint returned all 875 rows. The imports use a 12-hour freshness window and immutable observations. Replay on the disposable database produced no new rows. [Burlex table](https://burlex.bg/kolkostruva/)
- Checked five exact Techmart SKUs against EUR product-page structured data. Initial live API testing exposed a pre-existing unscoped comparison that returned a Techmart quote in Мадан despite zero technology branches there. Expired only the five pilot offers pending the verified rollout. Tested the published KARAI Fuel Index feed on the cloned database with 17 indicative chain prices for six chains and three supported fuel types. [KARAI methodology and licence](https://karai.bg/fuel-prices/indeks#metodologiya)
- The owner requested retention of project communication in the repository. Added the reconstructed conversation to `docs/PROJECT_COMMUNICATION.md` and linked it from the handoff. Prior assistant messages absent from the available history cannot be transcribed. [Project communication](PROJECT_COMMUNICATION.md)
- Render deployed the exact backend merge at 11:36 Sofia time after automatic deployment did not queue. The paginated merchant directory returned 285 active entries and included all 193 Sofia addresses. The live scoped feeds returned five Techmart prices and 17 KARAI prices across six chains. Sofia returned a two-item Techmart basket at €303.99 (€114.99 and €189.00) with indicative online scope. Мадан returned zero Techmart prices and quotes. A two-item grocery basket yielded separate complete local results at both Burlex addresses. The verified fuel coverage is А95, дизел and LPG. [Live readiness](https://spestoslav-api.onrender.com/ready) · [Backend deployment](https://dashboard.render.com/web/srv-dbs313ei0phs73bvvd00/deploys/dep-dc20hud9fdbs73c2rufg)
- The 390 px web preview used the deployed API with simulation disabled and showed the indicative Techmart item prices and total, the attributed fuel price and the merchant directory. The five single-row fuel choices passed geometry checks at 320 px with a 1.3 font scale in all six supported languages. Mobile tests, TypeScript, Ruff and diff checks passed. [Comparison](references/beta-live-sofia-comparison.png) · [Fuel](references/beta-live-sofia-fuel.png)
- Next actions are to wire recurring source refresh, extend coverage to more merchants and representative thumbnails, and complete authenticated and peripheral workflow checks before requesting beta APK approval. The reviewed collectors are published separately from Android release work.

## 23 November 2026 — grouped fuel results

- Implemented one row per chain using the existing online and station price indexes. The count includes local stations using the shared estimate and those with the same displayed station price. Different confirmed station prices show as address and price within the chain entry. The price expiry timer now also covers indicative offers.
- Live Sofia browser verification found six A95 chain entries for 113 stations, including EKO at €1.51/L for 27 branches. An injected browser-only EKO price of €1.49/L displayed separately with its address and reduced the count to 26. Switching to diesel removed that exception. [Grouped fuel preview](references/beta-live-sofia-fuel-grouped.png)
- Mobile tests, TypeScript, Ruff and diff checks passed. Backend pytest reported 110 passes and seven skips in the local environment. Live readiness, the paginated merchant directory and public auth configuration responded successfully. The unauthenticated receipts request was denied and live feedback returned unavailable. Authenticated live sign-in and receipt acceptance, live feedback delivery and recurring price refresh remain open. APK packaging still requires explicit approval.
- Continued the workflow checks using fresh temporary receipt storage and Bulgarian Tesseract data. The backend suite passed 111 tests, including real Bulgarian OCR, with six checks skipped because they require disposable PostgreSQL. The isolated feedback fixture passed provider acceptance, provider failure and disabled-service checks. Live feedback remains unavailable.
- The full local browser workflow passed with fresh receipt storage. It verified camera and image barcode decoding, sign-in with fixture credentials, receipt upload and Bulgarian OCR, review and deletion, and manual barcode entry after camera denial. The scanner now reports the permission-specific message when the browser rejects a camera stream. Mobile tests and TypeScript passed after the correction.
- Next verify authenticated sign-in and receipt upload against the live service with an authorized test account. Recheck live feedback once delivery is enabled. Recurring price refresh and explicit APK approval are still pending.

## 23 November 2026 — refresh cadence and account recovery audit

- The owner specified two grocery source checks per week, one fuel check per day and a forgotten-password option for signing in on a new device. The owner will report the physical-device result.
- The current Burlex collector uses a 12-hour expiry and KARAI uses 24 hours. The API omits expired prices from live queries. Verified the existing workflow schedules and recorded the need to exercise expiry and a missed refresh at the new cadence.
- The signed-out screen and deployed app API have no password-reset flow. A read-only check of the configured Neon Auth OpenAPI schema confirmed password reset endpoints, including email OTP. Live delivery and the recovery experience are unverified. The basket and preferences use device-local storage.
- Next implement the source jobs and expiry presentation, then add the sign-in recovery control and verify it with an authorized test inbox and a fresh session. Keep authenticated live receipt acceptance and collection coverage in the beta checklist. [Beta checklist](PREVIEW_006_BACKLOG.md#backend-and-beta-acceptance)

## 23 November 2026 — daily price checks and password recovery

- Recorded the updated cadence of one check per day in all three categories. Added a read-only workflow at 11:17 UTC in standalone main commit `73a0be1`. Local runs found 500 raw price rows per Burlex branch, five Techmart offers and 17 KARAI chain prices. The first hosted run passed all three category jobs and generated three reports. A simulated primary failure retained the secondary archive result. Current application price publication remains separate. [Hosted checks](https://github.com/Per5on/spestoslav/actions/runs/45184089105)
- Verified availability of the dated „Колкострува“ archive and inspected 63 downloads in the 22 November ZIP. The Sofia Burlex branches were „Надежда“ and „Свобода“. Verified a GTIN match for a Techmart and Technopolis handset and noted that Technopolis disallows general automated reads. Eco Petrol adds independent chain coverage. Fuelo needs eligible API access. [Source notes](CODEX_HANDOFF.md#daily-price-source-checks)
- Implemented the signed-out recovery flow and managed-provider bridge. The app accepts the email code and a new password, gives a neutral response to a code request and returns to sign-in after reset. Local browser tests passed invalid code, reuse rejection, old password rejection and new password sign-in. Backend tests reported 112 passed and six disposable PostgreSQL skips. Mobile tests, TypeScript, Ruff and whitespace checks passed. [Sign-in](references/beta-forgot-password-sign-in.png) · [Email step](references/beta-forgot-password-email.png) · [Code step](references/beta-forgot-password-code.png)
- Next use the final checks the owner supplies after reviewing the preview. Verify live recovery with an authorized test inbox before APK approval. Live code delivery and price publication are still open.

## 23 November 2026 — public data and responsiveness audit

- Verified the public data candidates in the handoff, sampled the NSI JSON archive and Open Prices country coverage, and reviewed licence and product-identity boundaries. The most direct next import work is an NSI locality cross-reference for KZP branch matching and a small reviewed exact-GTIN batch. The shared database still has zero verified barcode rows and seven image mappings. [Audit](CODEX_HANDOFF.md#public-data-and-responsiveness-audit)
- Read-only Neon diagnostics showed 15 MB total and about 416 kB estimated table waste. Query statistics were unavailable. The live unfiltered Sofia response carried 875 grocery price rows across two pages and about 40 kB compressed.
- The candidate scopes the price feed by category, renders confirmed prices independently of indicative ones, avoids a duplicate catalogue state update and caches normalized search data. Removed six unused translations. A delayed-source browser test and the 2,000-product search benchmark passed. Mobile tests and TypeScript unused-code checks passed. Backend pytest reported 112 passes and six PostgreSQL-only skips. Ruff and whitespace checks passed.
- Next stage the official-code and barcode mappings in a disposable environment, then measure Android tap and scroll responsiveness, first catalogue paint and cold versus warm network timings when the owner supplies the device checks. No shared imports, database maintenance or APK packaging took place.

## 23 November 2026 — Beta_10.8 preparation

- Reviewed six official locality codes and four handset GTINs. Matched 1,358 КЗП regular price rows by retailer code, catalogue name and address across two existing Burlex Sofia branches. The archive identifies 22 November as the source date. Used EUR under the КЗП source rule.
- Applied migration 0009 and the guarded import on a disposable clone. Replay preserved exact counts of six locality mappings, four verified GTINs and 1,358 historical prices. Applied the same transaction to the shared database. Current prices remained at 875, existing locality count at 5,291, product count at 2,005 and branch count at 286.
- Assigned build sequence 014, app version 0.5.7 and candidate branch `Beta_10.8`. Prepared the full [changelog](../CHANGELOG.md). The deployed barcode endpoint returned the right product and verified GTIN for all four codes and their padded aliases. The exact Beta_10.8 source `d7ab470509da5d9799691f0b76f88fba035ca6ea` passed both hosted PostgreSQL test jobs. A live browser scan from a generated EAN-13 image resolved the expected phone. The sample €4.29 КЗП observation appears in history and its current-price result is empty. [Backend checks](https://github.com/Per5on/spestoslav/actions/runs/45188574699) · [Draft PR](https://github.com/Per5on/spestoslav/pull/23)

- The initial Beta_10.8 ARM package passed. The owner then added „За приложението → Трети страни“. Moved the visible source credits into the new section and kept source metadata on the data records. The first artifact is retained and superseded. [First candidate run](https://github.com/Per5on/spestoslav/actions/runs/45188561983) · [Browser preview](references/beta-10.8-third-parties.png)

- Beta_10.8 final source `cb8d73636d6f2d477bf4cabccc285ab2a8daf469`. The updated credits screen passed browser navigation, narrow layout, link and attribution checks. Catalogue and fuel retained the illustrative-photo and indicative-price notices. The signed ARM test APK for source `cb8d736` passed Android CI for `arm64-v8a` and `armeabi-v7a`. Both hosted PostgreSQL jobs passed. Physical installation and camera scanning are pending. [APK artifact](https://github.com/Per5on/spestoslav/actions/runs/45191123258/artifacts/14826956549) · [Android run](https://github.com/Per5on/spestoslav/actions/runs/45191123258) · [Backend checks](https://github.com/Per5on/spestoslav/actions/runs/45191136452) The downloaded archive and APK both verified. APK SHA-256 `ad5886c126f53102767e2b0cef8b1401893abbde8c3e9bae23e533c6f6f7e385`. The draft PR stays open and the beta backend was not deployed. [Changelog](../CHANGELOG.md) · [Draft PR](https://github.com/Per5on/spestoslav/pull/23)

## 23 November 2026 — Beta_10.8 document review

- Compared `check_and_verify.docx` with APK source `cb8d736` and branch head `f8182a9`. Both hosted PostgreSQL jobs passed. The daily job writes reports only. Live publication needs a schedule aligned to source validity, retailer reuse terms, and counts that distinguish a replay from a source-precedence conflict or lost coverage.
- Confirmed no API-side recovery throttling and that the request route can return a provider 422. Sign-in and recovery already trim email. The existing test covers a rejected code and malformed input. Provider attempt limits, account-neutral outcomes, and session revocation need separate validation before deployment.
- Offline malformed KARAI responses reproduced an uncaught timestamp type error and decimal parse error. The missing SQL delimiter check is defensive because the normal renderer inputs are allowlisted or converted to validated numeric strings. A Techmart product with no eligible offer can be skipped today. An HTTP or SKU error still aborts the batch.
- The existing backlog already covers read-only expired submissions and a dry-run-first receipt orphan sweep. The fixed feedback recipient is an existing project decision. Confirmed 14 new screenshot files and about 8 MiB of current tracked reference files. Keep original records and treat repository layout, attribution-link stability, CI dependencies and app decomposition as maintenance.
- Review only. No implementation, patch application, sweep, deployment or new build. The actionable next work, if approved, is price publication validation and recovery endpoint hardening before live rollout. [Hosted checks](https://github.com/Per5on/spestoslav/actions/runs/45191136452)

## 23 November 2026 — bug-fix build 015

- The owner confirmed missing prices and requested a bug-fix build, a check of expiry, password policy and attempt and search limits, a cached price database, and removal of `docs/12.docx`.
- Isolated PostgreSQL validated 875 Burlex matches, five Techmart matches and 17 KARAI matches. An identical replay wrote zero rows. Applied 51 already reviewed branch records to the shared directory in Varna and Veliko Tarnovo and refreshed the 17 KARAI offers. The live API and browser verified coverage in those locations. The SQLite base passed integrity checking with 1,022 staged observations, 2,005 catalogue records and 1,563 directory records.
- Added API request limits, account-neutral reset responses, read-only expired-submission handling, catalogue price prioritization and resume refresh. Local backend tests, mobile tests, strict TypeScript, Expo dependency checks, Ruff and live browser smoke passed. The scheduled publisher is staged. [Build notes](BUG_FIX_015.md) · [Browser preview](references/bug-fix-015-varna.png)

Build 015 completed at exact source `430abff`. Both ARM ABIs, the signature, download checksums and SQLite integrity passed. Confirmed the €314 Varna basket, locality exclusion, live barcode-image lookup, fixture recovery and private receipt workflow. Physical-device and live managed-auth tests remain ahead. [APK artifact](https://github.com/Per5on/spestoslav/actions/runs/45210084849/artifacts/14836831458) · [Android checks](https://github.com/Per5on/spestoslav/actions/runs/45210084849) · [Backend checks](https://github.com/Per5on/spestoslav/actions/runs/45210224790)


## 23 November 2026 — Велико Търново device follow-up

- The owner confirmed installation and said the camera appears to work. They reported missing prices and identified Велико Търново. Before the data update, the API returned zero grocery and technology prices, and 17 indicative fuel offers. Build 015 rendered six A95 prices from the live API.
- Checked official Burlex public listings for four already verified branches. Matched regular prices by branch address and exact catalogue code and normalized product name. Isolated publication inserted 617 for Чолаковци, 748 for Търговски парк, 729 for Пазара and 619 for Магро. Identical replay published zero updates.
- The same bounded publication added 2,713 current-price rows to the shared branch. Live API pagination confirmed 835 distinct products and four branches. A live two-item basket returned €4.20 and build 015 rendered bananas from €1.10 in the browser after publication. [Official Burlex table](https://burlex.bg/kolkostruva/)
- The one-time observations expire after 12 hours. The next operational step is to enable a cleared recurring price source and check its coverage before expiry. Technology still needs eligible offers from retailers serving the city. The existing Android APK can consume the update.

- The owner confirmed that grocery prices loaded on their phone in Велико Търново after refreshing build 015. This confirms the device check for the one-time publication. Scheduled publication is still pending.


## 23 November 2026 — nationwide directory validation

- The owner reported missing prices in Пловдив and requested completion of the interrupted nationwide validation. The shared database held 337 directory records before and after this validation. Executed the import on isolated Neon branch `br-steep-violet-bazjkpg3`.
- Seed SHA-256 `94fe35dfa96c3e607b3cc9ca0cb9fc19a87039ec6c730a81d778d41b98043771`. Validated 1,563 records for provenance and canonical locality, then applied 16 bounded SQL batches. The isolated directory grew from 337 to 1,586 total rows. It has 1,585 active branches and retains one inactive legacy record. The replay preserved all row counts and full branch-record digests. The normalized active-branch identity query found zero duplicates.
- The isolated result has 724 fuel branches in 241 localities, 687 grocery branches in 108 localities and 174 technology branches in 55 localities. Пловдив has 41 fuel, 45 grocery and 12 technology branches.
- The paired price-coverage audit at about 21:15 Sofia time found eligible prices in 241 fuel, 2 grocery and 10 technology localities in the isolated result. The shared database returned 3, 2 and 2 respectively. Пловдив had three fuel types, five technology products and zero grocery products with eligible prices in the isolated result. Offer counts are time-sensitive. New directory rows make existing eligible offers visible in their locality.
- The validated nationwide import and existing price coverage audit are ready for live rollout review. The next operational work is publishing the validated directory and identifying a fresh matched grocery source for Пловдив and other uncovered cities.


## 23 November 2026 — nationwide rollout and build 016

- The owner requested implementation of the validation findings and preparation of the next build. Published the exact verified 1,563 seed records to the shared branch in 16 bounded batches. Verified 1,585 active branches and one inactive legacy record. Live API returned 45 grocery, 12 technology and 41 fuel branches for Пловдив.
- Recollected the five reviewed Techmart indicative online offers and 17 KARAI chain offers. Published the same statements after isolated matching. Live Пловдив reads confirmed five technology and 17 fuel offers and zero eligible grocery prices. The first verified technology and fuel offers expire at about 09:22 and 21:22 on 24 November, respectively, Sofia time. The available official grocery archive was dated 22 November. [Official grocery archive](https://kolkostruva.bg/opendata)
- Paired source and locality checks showed current price coverage in 241 of 241 fuel localities, 10 of 55 technology localities and 2 of 108 grocery localities. Eligible prices remain time-sensitive.
- Prepared build sequence 016, label 10.10 and version 0.5.9. Added an empty local price notice in the grocery and technology footer and added the reviewed Велико Търново branches to the staged recurring grocery publisher. The scheduler awaits activation.
- Local backend reported 120 passes and seven PostgreSQL-only skips. Ruff, mobile unit checks, strict TypeScript, Expo dependencies and Android public configuration passed. When the initial request timed out, repeated health, readiness and the direct store and price reads. Live browser retry passed for Пловдив grocery, technology and A95 fuel. [Visual proof](references/preview016-plovdiv-grocery.png)
- Android packaging remains the next step for the prepared candidate. Verify the managed recovery settings and grocery-source coverage separately.

- Recorded the build 016 release plan after the owner requested a TODO and future-release changelog. Both hosted PostgreSQL jobs passed for candidate `dcbdea2`. Packaging, device verification, recurring source publication and live account and email checks remain open. [Release TODO](PREVIEW_006_BACKLOG.md#build-016-release-plan) · [Hosted checks](https://github.com/Per5on/spestoslav/actions/runs/45249343835)


## 23 November 2026 — subscription planning and historical defects

- Drafted the future subscription plan with a free comparison tier, a proposed Plus alert tier, tentative pricing, Play Billing integration and launch checks. [Plan](SUBSCRIPTION_PLAN.md)
- The owner asked to focus remediation on historical defects. Reproduced the receipt upload cleanup problem when a database commit succeeds and its reply is lost. The candidate preserves the referenced image in that case, returns a retryable 503 and recovers the original receipt on a same-key retry. A known pre-commit failure still cleans up its image. Storage cleanup errors preserve the original failure result.
- Local backend tests reported 122 passes and seven skipped PostgreSQL-dependent checks. Ruff and whitespace checks passed. Updated the backlog to reflect the existing expired-submission fix and retain a report-only orphan audit, live account/mail checks and price coverage as open. [Remediation TODO](PREVIEW_006_BACKLOG.md#historical-defect-remediation)
- Both hosted PostgreSQL jobs passed for receipt fix source `0c2afb8`. The next check is receipt retry behavior on the deployed backend. [Hosted checks](https://github.com/Per5on/spestoslav/actions/runs/45251812461) Paid checkout and Android packaging remain separate approval steps.


## 23 November 2026 — saved theme at startup

- The owner reported a brief default-theme flash before the saved theme was restored. The candidate waits for saved preferences and dismisses the Android splash after the themed screen is laid out.
- The browser regression deliberately delayed preference restoration and confirmed the header was absent during the read. The first header used the saved custom palette and the location field used dark mode. Responsive checks in six languages, mobile unit tests, strict TypeScript, Expo dependencies and generated Android splash configuration passed.
- Next verify a cold start on a physical Android phone with a saved custom palette and with dark mode after build 016 is packaged.

## 23 November 2026 — catalogue loading and Android background sync

- The owner reported slow catalogue loading, especially „Горива“, and uneven behavior across tabs. The old app saved grocery and technology product metadata. Fuel products, local branches and both price feeds started with network reads.
- Candidate 016 saves fuel product IDs and type mappings and keeps separate caches for local branches, confirmed prices and indicative prices. It shows saved rows by category and exact locality while refreshing and discards expired offers. Cache entries for quotes expire after 24 hours at the latest. It fetches the other tabs after the active tab settles and shares concurrent requests for the same data. A successful empty response replaces old results and a network error preserves usable cached rows.
- Android gets pull-to-refresh on each catalogue tab and a connected WorkManager job targeting a minimum interval of 60 minutes. It fetches public data for the saved town. The server-side source publication schedule remains a separate rollout item.
- The delayed Sofia browser fixture showed a saved A95 price in 140 ms after switching tabs, before the held fuel requests returned. It replaced the saved price when the response arrived and cleared it when switching to Пловдив. The mobile suite verifies same-scope request sharing, expiry, loss of connectivity, erasure and mocked Android task registration. TypeScript, responsive browser checks and Expo configuration, module linking and Android JavaScript export passed.
- Next after packaging approval, verify pull-to-refresh, timed cold and warm loads, and an actual Android background job on an ARM phone. [Release TODO](PREVIEW_006_BACKLOG.md#build-016-release-plan)
- Both hosted PostgreSQL jobs passed for catalogue sync source `504f36b`. A second browser run confirmed that leaving „Храни“ open warmed the fuel and technology caches before either tab was selected. [Hosted checks](https://github.com/Per5on/spestoslav/actions/runs/45254713574)


## 23 November 2026 — release documentation and repository rename

- Amended the unreleased build 016 notes and TODO to list Android pull-to-refresh individually, explain cache-first loading and background sync, and distinguish the browser evidence from the pending physical-device tests. Retained the owner’s request in the project communication log.
- Confirmed repository ID `1457549969`, no GitHub Pages site and no resolved repository at the proposed name. A settings permission check using the existing name returned HTTP 403 from GitHub. The current name and remote still resolve to the existing project.
- The latest available scheduled receipt worker run passed under the current name. The live service rejects unauthenticated worker claims, and the worker identity verifier pins the current slug in the signed subject and workflow reference. Prepared draft PR #25 to support the old and new names using matching claims, the same immutable IDs, and the existing main-branch and GitHub-hosted runner constraints. All 18 focused tests passed locally. The full local suite reported 99 passed and seven PostgreSQL-only skips. Both hosted PostgreSQL checks passed for `67429c0`. [Compatibility CI](https://github.com/Per5on/spestoslav/actions/runs/45255569838) · [Worker run](https://github.com/Per5on/spestoslav/actions/runs/45135180840) · [Compatibility PR](https://github.com/Per5on/spestoslav/pull/25)
- Next, approve and deploy the isolated compatibility patch and rename the existing GitHub repository from a session with Administration write access. Verify the unchanged repository ID, pull requests and scheduled worker, then update the local Git remote and current links. APK approval remains pending. [Rename checklist](PREVIEW_006_BACKLOG.md#repository-rename)


## 23 November 2026 — thumbnail database and visual reconciliation

- The owner deferred the repository rename and reported missing and visually inconsistent product images. They requested inspection, release documentation and backlog closure after build verification.
- A read-only database query confirmed 14 group/category symbols in `spestovnik_thumbnails`, all 160 × 140, totaling 13,600 bytes. The live API was ready and both catalogue snapshots returned 200. Its OpenAPI schema omitted the thumbnail routes and the manifest returned 404. The candidate source includes the route and server-side database configuration. The mobile catalogue renders `image_url` or bundled artwork and has no manifest lookup. [Live manifest](https://spestoslav-api.onrender.com/api/v1/thumbnails)
- The live catalogue snapshots returned 1,000 products per tab. „Храни“ had six links, covering two records each for bananas, lemons and carrots. „Техника“ had one link, for Samsung Galaxy A17. All seven images returned HTTP 200 and decoded as 160 × 140 WebP. The local visual inspection found realistic milk, oil and sugar references, grocery outlines, colored technology pictograms, a cup for kettles, and a sharp product photo for the Galaxy. The database symbols are a further green-outline set.
- Added the production route and app wiring, matched artwork and coverage, cached update behavior, and device acceptance to the release TODO. Mark backlog items resolved after the installed build and applicable live checks pass. The thumbnail work remains pending, and the APK still awaits approval. [Release TODO](PREVIEW_006_BACKLOG.md#thumbnail-reconciliation) · [Future changelog](../CHANGELOG.md#planned-for-the-next-approved-build)


## 23 November 2026 — thumbnail fix and price verification review

- Implemented and previewed 33 representative 160 × 140 WebPs totaling 53,122 bytes. The shared style follows the approved milk, oil and sugar references. Catalogue and basket use the same artwork. Exact product-linked photographs retain priority. Common names and types route to relevant representative art, including tomatoes, bananas, a kettle and an espresso machine.
- The app reads a versioned manifest. The API checks the image digest and can serve matching database bytes or the bundled server copy. The app shows bundled artwork immediately and keeps it if a URL fails. The additive catalogue seed preserves the existing symbol table.
- Local backend checks reported 124 passes and eight skips requiring disposable PostgreSQL. Strict TypeScript, mobile tests, Android JavaScript export, six-language responsive toolbar checks and the browser thumbnail checks passed. The browser exercised the live-shaped API response, a broken product photo, manifest outage and zoom in both categories. The owner approved the visual samples. Live deployment, package generation and installed-app checks are pending. [Approved fixture preview](references/preview016-thumbnail-reconciliation.jpg)
- Inspected the daily checker and staged publisher. The publisher uses Burlex for grocery branch prices, Techmart for online offers and KARAI for indicative fuel chain prices. The official grocery archive has a separate historical importer. Fuelo requires approved station matches and feeds observations to review. The local cache currently deduplicates without a source or scope in its key, so it cannot retain all corroborating observations. Recorded a dry-run reconciliation task that preserves provenance and scope, checks overlapping validity, reports disagreements and tests replay before publication. [Price verification tasks](PREVIEW_006_BACKLOG.md#multi-source-price-verification)
- Both hosted PostgreSQL jobs passed for `6bfb355`. The suite includes replaying the artwork seed twice in an isolated schema and reading the verified bytes from that database through the API. [Hosted checks](https://github.com/Per5on/spestoslav/actions/runs/45258377135)
- Reproduced the price-cache collision in an isolated SQLite file. Two conflicting observations for the same branch, item and timestamp from different sources produced one retained row. The multi-source TODO starts with retaining both observations.


## 23 November 2026 — nationwide price-source audit and regression check

- Paginated the live merchant directory and both public current-price feeds at about 22:25 Sofia time. Joined on active branch and retailer identifiers across 1,585 branches, 253 localities and 28 regions. The API returned 3,588 current Burlex branch prices for София and Велико Търново and 22 indicative online offers, of which five were Techmart and 17 were fuel. Eligibility counts were 2 of 108 food, 10 of 55 technology and 241 of 241 fuel localities. [Public directory](https://spestoslav-api.onrender.com/api/v1/merchant-directory) · [Public branch prices](https://spestoslav-api.onrender.com/api/v1/prices/current) · [Public indicative offers](https://spestoslav-api.onrender.com/api/v1/national-offers)
- Streamed the 15, 21 and 22 November official grocery archives. Joined reviewed merchant legal IDs with official locality codes using settlement, municipality and region. Used a unique normalized numbered address or reviewed branch label to identify branch candidates. Accepted 60, 61 and 60 standard source files respectively. Nonstandard file counts were five, three and three. Usable positive regular rows were 849,661, 985,184 and 844,034. They covered 159, 160 and 160 official locality codes across all 28 regions. Address candidates were 316, 385 and 315 branches. The three-day intersection was 314 branches in 74 directory localities. The chain/locality-only intersection was 94 localities. Kaufland had 70 address candidates on 21 November and no file on the other sampled dates. [Official archives](https://kolkostruva.bg/opendata)
- On 22 November the two-source audit found matching branch identities at four active Burlex branches in Велико Търново. Sofia's two current branches and two archive branches are distinct. The 2,711 shared branch/SKU values all matched current prices after conversion by the fixed BGN-to-EUR rate, although the sources were observed on different dates. The existing historical loader declares EUR and stores the archive values without conversion. Sampled both imported Sofia branches via the live history endpoint and confirmed SKU 100015 at 4.29 where conversion yields €2.19. A guarded repair is needed for the sealed 1,358-row batch. The current-price feed contained only separately sourced direct Burlex prices.
- KARAI returned 17 fresh indicative chain offers. A95 and diesel reached 241 fuel localities, LPG 236, and neither premium grade was in the source. The Fuelo station mapping file is empty. Techmart's five offers reached ten localities. Technopolis has locations in 26 towns, with a combined directory reach of 28 when unioned with Techmart. Its automated access check returned HTTP 403. The additional reach is potential only.
- Regression checks passed for the mobile suite, strict TypeScript, JavaScript dependency tree, Expo dependency compatibility and Android background module resolution. The local backend suite reported 124 passes and eight PostgreSQL-only skips. The existing hosted PostgreSQL checks passed for runtime source `6bfb355`. Inventory validation found zero duplicate branches or unmatched localities in the seed. The installed Python dependency check and all declared backend/test version checks passed. Historical currency conversion remains open. [Hosted checks](https://github.com/Per5on/spestoslav/actions/runs/45258377135)
- Next, prepare and verify the isolated currency repair, then pilot overlapping grocery observations using the multi-source verification rules. No new data was published during this audit. The APK remains pending approval. [Release TODO](PREVIEW_006_BACKLOG.md#multi-source-price-verification) · [Unreleased changelog](../CHANGELOG.md#nationwide-price-source-audit--23-november-2026)
- Stopped the nine project preview and fixture processes after verification and confirmed none of those processes remained. The workspace connector exposes status and configuration controls. Instance shutdown is unavailable from this session.

## 24 November 2026 — preview 10.8.1 currency and regression checks

- The owner approved the bug-fix APK. The candidate uses the display label 10.8.1, app version 0.5.9 and Android version code 16.
- Checked source amounts through EUR storage and display. Burlex uses the fixed 1.95583 BGN-to-EUR rate for the direct table and the reviewed 22 November archive. Techmart and Fuelo validate EUR on their source payloads. The KARAI feed publishes its amounts in EUR and the validator rejects an explicit conflicting currency. Basket comparison checks the EUR response, and receipt OCR recognizes explicit EUR, €, and ЕВРО while unconfirmed and BGN item amounts remain unpriced for manual review.
- The sealed archive repair normalizes 1,358 historical rows by source reference, observation identity, dates, and original amount. It leaves current prices untouched. Both hosted PostgreSQL jobs passed the isolated repair and replay test. The price cache now preserves more than one source for the same offer and timestamp. Automated multi-source publication remains open. [Backend checks](https://github.com/Per5on/spestoslav/actions/runs/45350943959)
- The browser regression exposed a catalogue-hook argument regression that disabled products and branch choices during receipt review. The receipt screen now requests product and branch data without price feeds. The complete browser rerun passed itemized basket comparison, synthetic camera barcode decoding, image and denied-camera fallback, receipt upload, Bulgarian OCR, product and branch matching, moderation and deletion. In the same candidate, responsive controls in six languages, saved-theme startup, and thumbnail delivery, zoom and offline fallback passed. Local backend tests with Bulgarian OCR reported 129 passes and eight disposable-PostgreSQL skips. Mobile tests, TypeScript, inventory and dependency checks passed.
- The live API was ready and served 17 indicative fuel offers and zero current branch or technology prices in the check. The live curated thumbnail route returned 404. Read-only source collection returned 3,731 grocery observations from six reviewed branches, five Techmart offers and 17 KARAI offers. Backend rollout, production history repair and fresh publication remain open.
- Started the approved internal ARM workflow on source `d82802717887abd2914fce125778484d55d2890e`. [Android workflow](https://github.com/Per5on/spestoslav/actions/runs/45351083931)
- The first APK attempt failed Android resource linking because the startup splash theme referenced a missing drawable. Added a transparent splash image to preserve the saved-theme startup behavior. Local Expo prebuild generated the referenced drawable at all five Android densities, and the metadata test verifies the configured file. Retried on `d1a6a2da08b581027012992c3f5795e3d7b3994f`. [First build log](https://github.com/Per5on/spestoslav/actions/runs/45351083931) · [Retry](https://github.com/Per5on/spestoslav/actions/runs/45352059558)
- The exact-source Android job passed clean dependencies, compilation, signature verification and both ARM ABIs. The downloaded APK name, package ID, version code and version matched the candidate. Size 43,873,698 bytes. SHA-256 `841e2ae92710989f4fb0466b6a76e821c16dead33596ba32b9c071698607f0d3`. [APK artifact](https://github.com/Per5on/spestoslav/actions/runs/45352059558/artifacts/14901017390) · [Android checks](https://github.com/Per5on/spestoslav/actions/runs/45352059558) · [Backend checks](https://github.com/Per5on/spestoslav/actions/runs/45352011056)
- Next, install or upgrade on an ARM phone and verify the saved theme, pull-to-refresh, background sync, camera and receipt flow. Roll out the backend and guarded history correction separately, followed by verified current-price publication.
- The APK uses the same package and signing certificate as build 015 and advances the version code from 15 to 16. These checks establish upgrade compatibility. A physical install and saved-data check remain open.


## 24 November 2026 — next preview preparation and performance check

- Staged virtualized catalogue and basket rows with an initial batch of 15. The Chromium fixture rendered 40 grocery cards initially and 80 after Show More in 10.8.1, versus 15 initially and 32 after scrolling in the candidate. The price refresh label passed standard and narrow toolbar checks in six languages. The underlying catalogue and price payloads are unchanged. Native performance measurements remain open.
- Reproduced one avoidable sign-in path. A protected receipt-list 401 discarded a valid session in 10.8.1. The patched build refreshed once and retried the safe read. Confirmed expiry still prompted for sign-in. The reported Android incident remains unverified. Managed Neon Auth handles password hashing and Better Auth defaults to scrypt. [Password hashing](https://better-auth.com/docs/reference/security)
- Inspected the Expo capture options, receipt upload limits and Bulgarian fiscal QR format. Recorded direct add, Android document capture and QR limits, with measurable acceptance checks. [Next preview TODO](PREVIEW_006_BACKLOG.md#next-preview-preparation)
- The full browser workflow passed after the change, including basket comparison, synthetic barcode camera, receipt upload, Bulgarian OCR, review, deletion and the injected session refresh. Mobile unit and TypeScript checks passed. The next Android checks will compare 10, 15 and 20 initial rows and exercise session restoration on the reported device. [Browser preview](references/next-preview-refresh-prices.png)


## 24 November 2026 — fuel price loading follow-up

- Confirmed that preview 10.8.1 already serves cached valid fuel prices by locality. The known delayed-network browser fixture displayed a cached Sofia A95 price in 140 ms. The next preview virtualizes the station rows. Both cold-load and repeat-load timing remain open on an Android phone.
- A read-only spot check for Пловдив after API locality lookup saw five grades in 198 ms, 41 stations in 215 ms, zero station-specific prices in 331 ms, and 17 indicative chain offers in 334 ms. These are parallel network request timings from the workspace against an already contacted host. They neither time a cold service start nor measure phone rendering.
- On the first uncached visit, the client loads grades, stations and price feeds concurrently. A displayed price still needs a matching grade, local station or chain, and eligible quote. The fuel notice currently can appear before those responses settle. Next verify cold start, cached revisit, slow refresh and the notice on an ARM phone. [Next preview tasks](PREVIEW_006_BACKLOG.md#next-preview-preparation)

## 24 November 2026 — next preview mock results

- Verified direct basket addition from search in „Храни“ and „Техника“ with no write request. Filter selection and clearing remain independent. Repeat addition, the basket cap, and the itemized comparison passed.
- Verified localized price-refresh labels, browser list batches of 10, 15 and 20, provider recovery after a protected read 401, and the receipt prototype. The prototype covered two sections, single-photo fallback, image limits and fiscal QR metadata. Strict TypeScript, the mobile suite, toolbar layout and the complete browser regression passed.
- With empty catalogue and price caches and 300 ms added per fuel request, median time to the first A95 price was 359 ms from tab selection and 847 ms from navigation. The cached offline revisit took 19 ms from tab selection. The cold screen showed the empty-price notice before the first price arrived. The Sofia price disappeared when the selected town changed to Пловдив.
- Profile Android startup and first-price delivery separately next. The APK still awaits explicit approval. [Report and screenshots](NEXT_PREVIEW_MOCK.md) · [Release TODO](PREVIEW_006_BACKLOG.md#next-preview-preparation)

## 24 November 2026 — product search simplification mock

- Removed the „Приложи“ and „Изчисти“ controls, selection checkboxes, associated state, handlers and translations. Tapping a suggestion adds locally. Enter opens catalogue matches across the active tab, and clearing the text restores the catalogue.
- Verified both tabs and all 154 „вино“ results at narrow width, with 15 initially mounted. The catalogue, six-language toolbar and full browser workflows, strict TypeScript and mobile tests passed.
- Compared twelve warmed browser trials per action and tab. Add-to-basket medians improved by 0.80 ms in „Храни“ and 1.30 ms in „Техника“. Opening matched results changed by −0.55 ms and +0.50 ms respectively. Android keyboard and responsive timing checks remain next, with APK packaging pending approval. [Search mock and timing](NEXT_PREVIEW_MOCK.md#product-search-follow-up)

## 24 November 2026 — thumbnail mapping and size audit

- Applied the existing mobile artwork resolver to both 1,000-row live catalogues and visually inspected the fallback pack. Reproduced biscuits with bread, beer with juice, and technology mismatches including a doorbell with a smart speaker and a tumble dryer with a washer. In „Храни“, 990 rows resolve to group artwork. In „Техника“, 189 have no specific matching type rule.
- The live catalogue manifest returned HTTP 404. The seven live product-linked photos use URLs without a SHA-256 version. The checked-in catalogue endpoint hashes all 33 WebPs and passed byte, header and outage checks. The disposable PostgreSQL test skipped because no test database was configured.
- Compared the resolver's 38 bundled WebPs with the signed 10.8.1 ARM artifact by SHA-256. All 38 were present. The 17 old mobile thumbnail and grocery-symbol files were absent. Two legacy server symbols had identical bytes. Repository cleanup and APK savings need separate accounting.
- Recorded coverage, content identity, compatibility, size and offline verification in the release TODO. The next step is to correct the mappings and show a candidate preview. [Thumbnail plan](PREVIEW_006_BACKLOG.md#thumbnail-reconciliation)

## 24 November 2026 — preview 10.9.1 plan and automated verification

- Added a PR and main-branch mobile workflow. It runs strict TypeScript, mobile unit and thumbnail checks, Expo dependency validation, an Android JavaScript export, and six local browser suites with isolated fixtures and automatic shutdown. Corrected the older menu test to look for „Обнови цени“. The existing backend workflow retains its PostgreSQL matrix.
- Local verification passed strict TypeScript, mobile tests, Android JavaScript export, six browser suites, Ruff, inventory, and 137 backend tests with disposable PostgreSQL. The runner recorded browser screenshots and reports. Those are local results for the working tree.
- Removed two obsolete mobile artwork folders after confirming there were no source references or packed copies. The 17 removed WebPs total 75,120 bytes. Their duplicate license text remains in the credited server symbol pack. The 38 active, unique WebPs still total 61,906 bytes. This reduces repository bytes without changing bundled thumbnail bytes.
- Recorded the combined release plan and baseline. The signing workflow now reports APK and WebP size against the signed preview 10.8.1. Next implement the artwork mapping and delivery fixes, then measure cold fuel loading. No new APK was packaged. [Preview 10.9.1 plan](PREVIEW_006_BACKLOG.md#preview-1091-bug-fix-release-plan)

## 24 November 2026 — preview 10.9.1 candidate verification

- Checked the full 2,000-row thumbnail fixture. Known biscuit, beer, doorbell, milk frother and dryer mismatches now use product-type artwork. The resolver uses neutral art where a type cannot be inferred. The tests compare 48 managed WebP payloads with their recorded SHA-256 digests, and the mobile client skips duplicate downloads of identical bundled artwork.
- The locality-scoped fuel snapshot reduced the cold path from four successful reads to one. The browser checked loading feedback, older-host fallback and locality isolation. Median tab-to-price time was 137 ms at 100 ms injected delay and 334 ms at 300 ms. Android and production timing remain open.
- Local verification passed seven browser suites, 138 backend tests with disposable PostgreSQL, strict TypeScript, mobile tests, Ruff and Android JavaScript export. The next action is hosted verification and backend rollout before signed packaging. [Candidate evidence](NEXT_PREVIEW_MOCK.md#preview-1091-fuel-and-thumbnail-checks)

## 24 November 2026 — signed preview 10.9.1 Android delivery

- The owner approved packaging. Source `2726bceaec6ee766dc4f4bb7159777ed33edc8ae` advanced the preview to Android build 017, app 0.5.10. The exact-source APK, browser workflow and both backend jobs passed. [APK artifact](https://github.com/Per5on/spestoslav/actions/runs/45425062806/artifacts/14936930787) · [Android build](https://github.com/Per5on/spestoslav/actions/runs/45425062806) · [Mobile checks](https://github.com/Per5on/spestoslav/actions/runs/45425040496) · [Backend checks](https://github.com/Per5on/spestoslav/actions/runs/45425040439)
- Verified the downloaded package, both ARM ABIs, the previous signing certificate and SHA-256 `a4e7101c718e83a167c2b22ec1278cae757abfdc8f89d1658aba78d09e7e0d08`. The APK is 43,965,037 bytes and its compressed WebPs total 538,990 bytes. The APK size changed by +91,339 bytes from 10.8.1.
- The production fuel snapshot and thumbnail manifest returned 404 during packaging. The candidate can use the existing routes and bundled artwork. Backend rollout, on-device startup timing and physical installation remain open.

## 26 November 2026 — hybrid build candidate

- Recovered hybrid source on top of `6673ead`. Strict TypeScript, mobile tests and scanner autolinking passed. Ran 148 backend tests locally, with nine skips due to the database fixture or optional local test dependencies. Separate ARM64 and ARMv7 builds use preview 10.9.1-hybrid, Android version code 18, and package `bg.spestoslav.preview.hybrid`. [Design and scope](HYBRID_PREVIEW.md)

- Verified that ordinary grocery and technology values come from the retailer online offer feed. The selected town filters basket retailers through the active store directory. Browser fixtures use different branch and published amounts, a retailer with two local branches, and a cheaper retailer outside town. Product cards and comparisons omit source and verification-status labels in all six languages.
- The live national-offer endpoint returned zero current grocery and zero technology offers at the 26 November check. Sites with branch-scoped data still need an eligible retailer-published online feed to show a price in the hybrid catalogue.

## 26 November 2026 — price publication and beta acceptance checkpoint

- Confirmed the older Android job had already completed and withheld the resulting APK. Kept the revised search, cache, pricing and publisher work uncommitted for owner review.
- The live API returned zero offers in all three categories despite 1,585 directory records. Verified that the default branch has daily source checks and lacks the separate publisher workflow. Source dry runs collected 3,746 Burlex branch observations, five Techmart offers and 17 KARAI prices. Disposable PostgreSQL publication and replay passed. It served 495 Burlex references, five Techmart offers and 17 KARAI fuel offers. Coverage remains partial in the product categories.
- Completed the 159 PostgreSQL-backed tests and seven browser suites. Strict TypeScript, mobile unit checks, Ruff, Expo dependencies, scanner autolinking and the Android JavaScript export passed. Five paired browser trials per condition measured 133 ms from the fuel tab for both candidates at 100 ms injected latency. Native timing and live coverage remain open.
- The source commit is the next approval checkpoint. Recurring publication must then be rolled out and verified, with broader retailer coverage, the native Android comparison, and separate APK approval. [Current checkpoint](HYBRID_PREVIEW.md#26-november--pricing-and-approval-checkpoint)

## 26 November 2026 — nationwide pricing correction

- The owner clarified that groceries and technology use the same retailer-published online amounts across all localities. Local addresses serve only to determine retailer eligibility for comparison. Corrected the prior city-level wording in the current handoff and release notes.
- Removed the branch-derived grocery references from the candidate publisher. Added mobile and API checks that changing locality can include or exclude a chain while a shared chain retains the exact published amount. The backend suite passed 158 tests after the publication correction. The focused publisher and API rerun passed 26 tests after adding the second eligible locality. Mobile checks, TypeScript and Ruff also passed.
- The source remains uncommitted. Next obtain source-commit approval and address recurring publication and coverage by retailer and product. APK approval remains separate. [Corrected checkpoint](HYBRID_PREVIEW.md#26-november--pricing-and-approval-checkpoint)

## 26 November 2026 — direct online offer publication and rebuild

- Confirmed the deployed T MARKET retailer record uses `tmarket.bg`, while the official online product URLs use `tmarketonline.bg`. The candidate API accepts that verified storefront alias for T MARKET only. Confirmed the publication workflow is absent on the default branch and GitHub Actions configuration metadata returns HTTP 403.
- Verified two T MARKET and five Techmart offers against the independently served FastAPI readback after using the restricted publisher role in disposable PostgreSQL. Wrote 17 KARAI chain estimates. Replay inserted zero rows. София and Пловдив had identical T MARKET offers, with the retailer excluded in Мадан.
- Removed branch-only price monitoring from the online workflow and fixed manual recovery when the mobile cache holds zero offers. Confirmed production still has zero online offers for both product categories. Next obtain source-commit approval and configure or confirm the remote publisher before running and checking a production refresh. APK approval remains separate. [Current recovery evidence](HYBRID_PREVIEW.md#retailer-publication-recovery)
- Rebuilt the Android JavaScript bundle and web candidate, and passed seven browser suites, mobile tests and strict TypeScript. The full PostgreSQL-backed suite passed 160 tests. A focused rerun after the final collection change passed 28 tests, along with Ruff and the workflow shell and missing-configuration checks.

## 27 November 2026 — same-product retailer comparisons

- Extended direct publication to BulMag and Ardes. Matched София Мел Екстра 1 kg across T MARKET and BulMag, and the exact black 4/64 GB Xiaomi variant across Techmart and Ardes. Added a reviewed BulMag store in Варна and validated the inventory and targeted import.
- A restricted simulation of the scheduled publisher collected and read back four grocery and six technology offers from live retailer pages. The public API comparison check passed with both retailers in Варна and failed against the current production API. GitHub default-branch publication and restricted connection settings still need activation.
- All 161 backend tests passed with disposable PostgreSQL. Mobile tests, strict TypeScript, Ruff and inventory validation passed. An inconsistent KARAI day and timestamp were rejected. Next obtain explicit approval for the source commit, then verify production publication, comparison and expiry recovery. APK approval remains separate. [Current evidence](HYBRID_PREVIEW.md#27-november--two-retailer-comparison-and-production-rollout)
- Ran the web app against the isolated API with real retailer prices and simulation disabled. Both product cards showed their online prices and the Варна basket displayed both eligible quotes. The first test export reused a cached simulation bundle. The clean export and browser check passed after clearing Metro's cache. The production API still had zero grocery and technology offers.

## 27 November 2026 — source approval and grocery names

- The owner approved the source commit. Pushed `e1d0d9e` to the hybrid branch and opened a production-only draft PR against main. The production PR preserves the default branch's separate Android release path. [Production PR](https://github.com/Per5on/spestoslav/pull/28)
- Dispatched the existing daily workflow with a read-only configuration preflight on the production branch. GitHub Actions passed an empty publisher connection and no usable approved product categories. The integration also returned HTTP 403 for repository secret metadata. Production publication awaits settings access or configuration by a repository administrator. [Hosted preflight](https://github.com/Per5on/spestoslav/actions/runs/45954276176)
- Prepared grocery-only grouping in the hybrid working tree. Original variants with active offers in up to two distinct chains can use a common descriptive name. Package sizes and egg grades remain separate. Comparison selects the lowest matching online offer per locally eligible retailer. Existing exact product IDs remain available to scanner and receipt flows. Strict TypeScript, mobile tests, Ruff and 161 PostgreSQL-backed tests passed.
- All seven browser suites passed after verifying the grouped banana label, original search aliases and unchanged representative artwork. The separate browser check using live sources in disposable PostgreSQL preserved both flour offers in Варна. Grocery grouping remains in the working tree for review.

## 27 November 2026 — third-party source review and live price recovery

- The owner asked for third-party copies of retailer offers and another API access check. Reviewed Broshura.bg, Pazaruvaj, and Колкострува. Broshura reuse terms, Pazaruvaj freshness, and the official archive's branch scope limit their immediate use in the nationwide feed. [Findings](HYBRID_PREVIEW.md#27-november--production-pilot-restored-and-third-party-review)
- Confirmed the public API was healthy with zero active offers and that the approved Neon connection could reach its backing database. Published four grocery and six technology offers from direct retailer pages and the reviewed BulMag branch through the existing publication SQL. Exact public readback returned all ten. The comparison check passed for groceries in Варна and technology in three localities.
- The current price rows start expiring at 21:00 Sofia time on 27 November. The recurring rollout still requires the GitHub Actions publisher secret and approved category settings. No APK packaging occurred.

## 27 November 2026 — price data registry and feed setup

- Added the direct retailers, branch sources, fuel sources and third-party candidates to the existing price-source registry. Recorded reuse, freshness and scope limitations alongside the previous Fuelo source. [Data repository](../data/README.md#retail-price-sources)
- Verified that the live Neon database is `bgprices` on branch `preview`. Documented the restricted role, repository secret and variable, hosted read-only preflight, first publication and scheduled renewal. The owner plans to configure the settings. [Feed setup](PRICE_FEED_SETUP.md)
- Ran the documented role SQL on disposable PostgreSQL and verified the publisher could read the required tables, insert and replay offers, and had no update, delete or private-table access in that configuration. Checked all 11 source/category registry rows for unique keys and valid source URLs.

## 27 November 2026 — activate and verify live price publication

- The hosted configuration check passed with the restricted publisher and both approved categories. The official-source dry run collected four grocery and six technology offers. All ten matched the public API by retailer, URL and EUR amount. The hosted source check succeeded. [Configuration check](https://github.com/Per5on/spestoslav/actions/runs/45963801361) · [Hosted source check](https://github.com/Per5on/spestoslav/actions/runs/45964493567)
- Merged the approved production PR after the successful check and activated the four-hour refresh workflow. The first live run published one fresh BulMag offer and five fresh Techmart offers. The API served all six and still returned four active grocery and six active technology offers in total. Comparisons passed for one grocery product in Варна and one technology product across three localities. [Production PR](https://github.com/Per5on/spestoslav/pull/28) · [First live run](https://github.com/Per5on/spestoslav/actions/runs/45964615435)
- T MARKET and Ardes returned prices in the direct dry run. Their four SKUs did not refresh in the first publication run, and their earlier valid prices continued serving. Keep third-party sources as backup candidates and track those two retailers on subsequent refreshes.

## 27 November 2026 — alpha2M source verification

- The owner approved the second mixed-architecture alpha source commit and the first scheduled price renewal check. Set the candidate label to `alpha2M`, build 019, app 0.5.12 and retained `bg.spestoslav.preview.hybrid`. The numerical Android version advances from 018. No runtime dependencies changed.
- Strict TypeScript, the mobile test suite, Expo dependency validation and the Android JavaScript export passed. All seven fixture browser suites passed. All 161 backend tests passed with disposable PostgreSQL on SQLAlchemy 2.0 and 2.1, including Bulgarian receipt OCR. Ruff and inventory checks passed.
- The candidate rendered the live Варна comparison for both categories in a local browser test using a read-only relay of the production API. Grocery offers were €1.15 from T MARKET and €1.23 from BulMag. Technology offers were €114.99 from Techmart and €158.99 from Ardes. With the new metadata, the 1,000-item grocery fixture rendered 331 distinct catalogue rows and kept the 1 kg flour and both retailer quotes. The production catalogue still omits the additive `source_category` field needed for full grocery grouping. The new contract is covered by the backend catalogue test.
- The fuel browser fixture measured median first price at 75 ms after tab selection on loopback and 332 ms with 300 ms simulated API delay. Native timing and APK size remain pending separate build approval and an ARM device test.
- GitHub had not queued the first scheduled run at the source checkpoint. Verify the scheduled job's fresh API readback and comparison coverage when it appears. Run hosted mobile verification on the `alpha2M` commit and retain the separate APK approval gate.
- Committed and pushed `alpha2M` as `2e2e4a5`. Hosted mobile verification passed on that exact commit. The live API recheck returned four active grocery offers and six technology offers, with both comparison checks passing. The first scheduled renewal had not appeared by 10:44 Sofia time. [Source commit](https://github.com/Per5on/spestoslav/commit/2e2e4a5919b5dc317cce4e2d0f50ddd40e24bd91) · [Hosted mobile verification](https://github.com/Per5on/spestoslav/actions/runs/45967450124)

## 27 November 2026 — alpha2M production readiness

- The owner approved signed ARM APK packaging only after successful scheduled renewal and completion of all release checks. Applied the approved grocery catalogue field to `main` separately. All 110 local backend tests and both hosted database checks passed. [Backend PR](https://github.com/Per5on/spestoslav/pull/29) · [Main CI](https://github.com/Per5on/spestoslav/actions/runs/45987524762)
- Render deployed the merged backend. The live catalogue and paginated product read exposed matching grocery source categories, with metadata on all 1,000 products. Production returned four grocery and six technology offers. The candidate rendered the grouped flour and both Варна comparisons with live prices. [Live deploy](https://dashboard.render.com/web/srv-dbs313ei0phs73bvvd00/deploys/dep-dc4m8ct6e07s73fqhhv0)
- At 13:08 Sofia time, GitHub still showed only the manual price-publication run. A bounded follow-up watch starts at 14:47 Sofia time. It verifies the scheduled workflow and fresh API coverage before it can dispatch the exact approved APK commit. [Publisher workflow](https://github.com/Per5on/spestoslav/actions/workflows/refresh-price-publication.yml)
- At 15:13 Sofia time the publisher was active, but GitHub still listed no scheduled run. The live API passed both price comparisons and a retry of readiness and grocery metadata checks. APK packaging remained gated. [Publication runs](https://github.com/Per5on/spestoslav/actions/workflows/refresh-price-publication.yml)

## 27 November 2026 — Моят магазин franchise coverage

- The owner approved retaining confirmed localities and branch-level prices when available. The official locator returned 297 records. Matched 231 branch addresses to 169 unique canonical localities. Held 65 unresolved locality records and one entry without a separate address. The disposable PostgreSQL import and replay both produced the same counts. [Official locator](https://www.moiatmagazin.bg/magazini)
- Applied the reviewed addresses in an additive Neon transaction. Public merchant directory pagination returned all 231 addresses in the expected localities. The franchise sets local selling prices independently from published promotional ceilings. No exact branch prices were found. The data-only seed and registry are prepared in the `data/moyat-magazin-directory` worktree. [Franchise price terms](https://www.moiatmagazin.bg/)

## 27 November 2026 — Моят магазин promotional price fallback

- The owner requires using the current recommended brochure maximum when an actual outlet price is missing. The official 23 November through 6 December campaign matched Deutsche Markenbutter 250 g to catalogue code 303619 at €1.69. Published and read back 231 outlet fallback rows in 169 localities with an exclusive expiry at 00:00 Sofia time on 7 December. The import preserved an actual current price and a local promotion in disposable PostgreSQL and replayed without duplicate writes. [Current brochure](https://www.moiatmagazin.bg/)
- The Android follow-up in `fix/moyat-magazin-price-fallback` consumes the labelled reference prices only in a locality with franchise branches, prefers actual local prices and excludes expired offers. A live browser check displayed €1.69 with the promotional maximum label in the grocery catalogue and Варна basket. The renewal watch still monitors production and waits for approval of the updated APK source before dispatching.
- Strict TypeScript, all mobile tests and all seven browser fixture suites passed. The local-price priority test used a confirmed quote higher than the promotional maximum, and the expiry test excluded the maximum at the exact cut-off.

- The owner approved the updated source. Prepare the signed ARM build only after hosted verification on the updated commit and a successful scheduled renewal.

## 28 November 2026 — restore fuel, product-first comparison and barcode verification

- Published 17 source-backed chain fuel prices through the existing importer after production returned zero. Verified those offers in София, Пловдив, Варна and Велико Търново. The production combined fuel route returns 404. The revised app displays the dated KARAI snapshot for three grades immediately, tries current online offers and retains recent failed-refresh values. Fuelo's documented API needs credentials, and its public site terms require permission for republication. Added the authenticated brand-average integration and scheduled fuel readback. Premium grades still need an eligible live feed.
- The revised comparison opens directly from a product card and keeps all offers from eligible chains by food family or technology type. It preserves product names, sizes and models. In the browser, the three simulated Lidl tomato variants all appeared, with the cheapest per kilogram highlighted. Saved rows hydrate current catalogue metadata before choosing the family. Published two real banana offers for Варна and four Techmart router prices from direct storefronts.
- The four previously verified GTINs still resolve in production. The candidate lookup returned the real public Nutella reference through Open Food Facts. The controlled browser test passed typed lookup, synthetic camera input, barcode image decoding, authenticated receipt upload, Bulgarian OCR and deletion. Physical ARM camera, document scan and production receipt acceptance are pending. The signed 019 source stays the existing approved APK checkpoint.
- Published the Ardes TL-WR820N after matching the exact manufacturer model to Techmart. Production readback in Варна showed €13.69 at Techmart and €13.99 at Ardes for the same router, alongside three other Techmart router models. The new publication entries are ready for the recurring workflow rollout.
- Passed 163 backend tests with disposable PostgreSQL and Bulgarian Tesseract data. Passed strict mobile types, model and cache tests, Expo dependency validation, the Android JavaScript dry export and the local browser suites. On a cold browser tab with API requests blocked, the first bundled fuel price appeared in 10–14 ms across completed runs. APK approval, Fuelo reuse access and physical ARM checks are still open.

## 28 November 2026 — merchant colors, fuel tab order and startup prices

- Moved „Горива“ to position one. Grocery and technology comparison rows now use consistent merchant colors and a one-point increase for merchant names. Checked light and dark contrast for every comparable merchant in the registry and verified the colors visually on real router quotes.
- Exported the startup pack from the public API. It includes six grocery offers and eleven technology offers in 8,179 bytes. A browser with empty storage and blocked API calls displayed grocery, technology and fuel prices. A fixture refresh then replaced the dated grocery price. Comparison keeps locality eligibility for dated offers and reserves the lowest-price badge for current quotes.
- Published and verified the in-stock JAR Computers TP-Link TL-WR820N at €13.81. In София and Варна, the same exact model also returned Techmart €13.69 and Ardes €13.99. More merchants still need eligible sources.
- Passed 164 PostgreSQL-backed tests, Ruff, strict mobile types and unit checks, all browser suites, and Android JavaScript export. The signed APK remains build 019. Next confirm broader live feeds and complete the physical-device checks before any approved packaging.

## 28 November 2026 — handoff reconciliation and release checkpoint

- Rechecked the signed build record. Hosted mobile verification passed on `c86efb4`, the 27 November scheduled renewal passed, and the signed Android run completed on the same SHA. Both APKs have Android version code 19 and app version 0.5.12. The follow-up remains local on `fix/alpha2m-fuel-grocery-scan`. [Mobile verification](https://github.com/Per5on/spestoslav/actions/runs/46027322812) · [Scheduled renewal](https://github.com/Per5on/spestoslav/actions/runs/46049263266) · [Signed build](https://github.com/Per5on/spestoslav/actions/runs/46054704600)
- The next observed scheduled run, at 04:55 Sofia time on 28 November, published one grocery and four technology offers. Grocery readback timed out, though both comparison checks passed while earlier offers were still valid. A later read found that those offers had expired and both comparisons had lost coverage. Direct retailer publication restored them. [Failed renewal](https://github.com/Per5on/spestoslav/actions/runs/46100379800)
- Production readback at 14:19 Sofia time passed readiness, showed six grocery, eleven technology and seventeen fuel offers, and confirmed the combined fuel endpoint still returned HTTP 404. The comparison verifier found two comparable grocery products in Варна and two comparable technology products across five localities. The earliest grocery offer was due to expire at 01:09 Sofia time on 29 November. [Production API](https://spestoslav-api.onrender.com/ready)
- Recorded the latest candidate checks and remaining gates in the handoff and changelog. Review the publisher changes and verify the next scheduled renewal through expiry, including public readback and both comparisons. Expand retailer coverage, enable the authorized Fuelo premium-grade feed, and measure startup, scanner and receipt upload on the same physical ARM phone with builds 017 and 019. A replacement APK requires explicit approval.

## 28 November 2026 — branch cleanup and next APK naming

- Audited 28 GitHub branch tips and all open pull request refs, release tags and active workflow references. Saved the exact tips of 13 branches in a verified Git bundle and removed those GitHub branches in one atomic push. Verified 15 remaining branches. Retained `main`, the build 019 branch, open pull request refs, unique work, and the branch referenced by the publisher setup guide.
- The removed branches whose tips remain in `main` or at release tags were `codex/backend-readiness`, `codex/preview-007-live-api`, `codex/preview007-verified-handoff`, `codex/receipt-worker-identity`, `codex/android-preview-001`, `codex/preview-003-navigation`, and `codex/preview-004-toolbar`. The retained hybrid branch contains the exact tips of `codex/alpha-preview10.6`, `codex/pre-alpha-009`, and `codex/preview-10.5`. The merged trees matched exactly for `tmp`, `fix/online-offer-locality-20261123`, and `fix/alpha2m-grocery-metadata`.
- Proposed `0.6.0-alpha.1` for the next APK with sequence `020` and Android version code `20`. The next naming change must preserve build 019 upgrade compatibility and both ARM packages. Candidate metadata is pending approval. [Release naming proposal](CODEX_HANDOFF.md#proposed-version-for-the-next-apk)

## 28 November 2026 — source, connectivity and UI audit

- Recollected and matched all 34 served amounts by merchant, product and source URL. Production served six grocery, eleven technology and seventeen KARAI fuel offers. Both live comparisons passed, with grocery coverage for two products in Варна and technology coverage for two products across five localities. The Techmart Redmi Note 15 source SKU 46638 supplied no usable offer. The latest observed scheduled renewal remains the 28 November failure. Fuelo premium-grade publication awaits authorized access. [Scheduled run](https://github.com/Per5on/spestoslav/actions/runs/46100379800)
- Both Neon databases answered read-only checks. The shared catalogue has 1,000 active products per comparable category and 1,817 active branches. All seven live product image URLs returned decodable 160 × 140 images. The separate thumbnail database has fourteen symbols and lacks the catalogue artwork table. Production catalogue and symbolic thumbnail manifests, the combined fuel route and barcode reference route returned HTTP 404. Grocery source categories appeared on all 1,000 rows. The live technology catalogue returned zero source-category values. The installed-build APK artifact links remain available. [Production readiness](https://spestoslav-api.onrender.com/ready) · [Signed build](https://github.com/Per5on/spestoslav/actions/runs/46054704600)
- Local mobile checks validated 49 bundled WebPs, with neutral artwork for 381 grocery and 134 technology entries. Seven Chromium suites passed at standard and narrow widths, including six-language toolbar checks, restored dark theme, thumbnail zoom, comparison cards and bounded read retries. All 164 PostgreSQL-backed tests, Ruff, strict TypeScript and mobile checks passed. Native timing and scanner acceptance still require the paired ARM device test.
- Median production response times from the audit workspace were 1,191 ms for the grocery catalogue, 1,213 ms for technology, and 589, 499 and 192 ms for the grocery, technology and fuel offer lists respectively. Chromium showed the bundled fuel price 12 ms after tab selection offline. The live fixture price appeared in 85, 138 and 332 ms at loopback, +100 ms and +300 ms network delay. Review deployment of the publisher fixes, combined fuel and thumbnail routes, and technology metadata, then repeat live checks through the next successful scheduled renewal.

## 28 November 2026 — catalogue thumbnail pack

- Prepared 59 generated representative images and three normalized copies of approved milk, oil and lemon artwork. Added an exact category and source-product-code map for the 1,000 grocery and 1,000 technology catalogue entries. The catalogue check now finds zero neutral placeholders across those records. Product variants share representative artwork by product type.
- Seeded the versioned catalogue pack on the dedicated Neon thumbnail database. Verified 110 current hashes against the stored bytes, totalling 213,188 bytes. The 14 legacy symbols remain available. Crop refinements use their own immutable hashes.
- The candidate displays the bundled artwork. The deployed catalogue thumbnail manifest still requires rollout. Once the route is deployed, verify the public manifest and a sample from each category against their hashes. APK packaging remains gated.
- Final WebP hashes passed the mobile checks and all 164 PostgreSQL-backed tests. Browser regression suites passed, and the Android JavaScript dry export succeeded with the final pack. The public manifest probe returned HTTP 404 after database readback.

## 28 November 2026 — APK naming approval and feedback verification

- Recorded the owner's approval of `0.6.0-alpha.1`, sequence `020`, Android version code `20`, and filenames for both ARM APKs. The next packaging preparation must apply the metadata and verify the upgrade from signed build 019 under the existing app ID and signing identity. APK packaging still requires its own approval. [Approved naming](CODEX_HANDOFF.md#approved-naming-for-the-next-apk)
- All 13 targeted feedback API tests passed, including validation, Brevo acknowledgements and rejection, and the submission quota. A separate API integration delivered a synthetic Bulgarian message to an isolated SMTP receiver over authenticated STARTTLS and returned HTTP 202. Verified the fixed recipient, Reply-To, and optional phone. The browser feedback checks passed for acceptance, provider failure, disabled sending when unavailable and draft preservation across the privacy link.
- At 18:16 Sofia time, the production availability endpoint returned HTTP 200 with `{"available":false}`. Next step for live delivery is to verify the remaining Brevo configuration, enable delivery after the sender and key are ready, and confirm one authorized message reaches the intended inbox. [Live availability](https://spestoslav-api.onrender.com/api/v1/feedback/availability) · [Feedback setup](FEEDBACK_SETUP.md)

## 28 November 2026 — build 020 preflight

- Applied the approved `0.6.0-alpha.1` metadata with sequence `020` and Android version code `20`. The workflow derives both ARM jobs and the approved filenames from the candidate metadata. Dry Android prebuild kept package `bg.spestoslav.preview.hybrid` and the same test signing certificate as build 019. A physical install over build 019 is still pending.
- Passed all 164 PostgreSQL-backed backend tests, the mobile test suite, strict TypeScript, Expo’s dependency check, Ruff, workflow lint, seven browser suites, Android prebuild and the Android JavaScript export. The browser checks included barcode decoding with a synthetic camera feed, private receipt upload with Bulgarian OCR, feedback states and individual product comparisons. A cold offline browser launch showed a bundled fuel price 11 ms after selecting the tab. This measures browser fixture behavior.
- The read-only publisher dry run collected six grocery, eleven technology and seventeen fuel offers. Techmart source SKU 46638 was unavailable. Public comparison readback passed for two grocery products in Варна and two technology products across five localities. The API was ready. Current national fuel prices covered three grades.
- The latest scheduled publication run failed at “Refresh approved categories and report coverage”. GitHub job and artifact storage denied access to the detailed output. The live combined fuel, catalogue thumbnail and barcode-reference endpoints returned HTTP 404, and feedback remained unavailable. Continue with the production rollout, confirm fresh offers after a successful scheduled run, and run hosted verification on the exact source. Request approval for packaging once those checks pass. [Scheduled run](https://github.com/Per5on/spestoslav/actions/runs/46149883612) · [Production feedback status](https://spestoslav-api.onrender.com/api/v1/feedback/availability)

## 28 November 2026 — scheduled renewal readback timeout

- The owner supplied the scheduled run output. The publisher committed one grocery and four technology offers. The technology API readback matched all four. Grocery readback returned `ReadTimeout`, causing exit code 1. The retailer collector also skipped three grocery SKUs and two technology SKUs.
- Read production directly and found one BulMag grocery and four Techmart technology offers with observation timestamps within the run window. Live comparisons passed for both categories. Production offered six grocery and eleven technology rows overall during the check. The later readback confirms visibility of the five offers and the workflow conclusion remains failed. [Scheduled run](https://github.com/Per5on/spestoslav/actions/runs/46149883612)
- Prepared a focused change on `fix/price-renewal-api-retry` and carried it into the build 020 candidate. The shared verifier retries public API GETs up to twice with one- and two-second backoff on transient transport and server errors. Exact price, source and observation matching remains required. Regression tests cover recovery after a timeout and a 503, stale offers, persistent 503, and immediate 404 failure. Eleven focused tests passed against the isolated `main` patch. The build 020 candidate passed all 166 PostgreSQL-backed backend tests.
- The patch is local. Next action is to roll the focused change out on `main` and observe a successful scheduled renewal. APK approval is still pending.

## 28 November 2026 — scheduled renewal fix merged

- Both hosted Backend tests jobs passed on PR #30 at `590c8ab`. The PR merged at 18:40 Sofia time, and GitHub confirmed `main` points to `5d31b4e3ed1a862095cc89e2f5e27304cdc0e453`. The owner's instruction to state the current action, next step and who owns it is in `AGENTS.md` on `main`. [PR #30](https://github.com/Per5on/spestoslav/pull/30) · [Hosted checks](https://github.com/Per5on/spestoslav/actions/runs/46166276313)
- Created a notification watch for an actual scheduled renewal with the merged fix. The next cron window is 22:37 Sofia time. Verify publication, both public readbacks and the live comparisons. APK approval is still separate and gated on the remaining build 020 checks.
- Both hosted Backend tests jobs passed on merged commit `5d31b4e`. The public API returned ready and both comparison checks passed on the existing six grocery and eleven technology offers. The first scheduled renewal with the new retry logic is pending. [Main checks](https://github.com/Per5on/spestoslav/actions/runs/46166366475)

## 29 November 2026 — scheduled renewal passed

- The first post-merge `schedule` run on `main` used `5d31b4e3ed1a862095cc89e2f5e27304cdc0e453` and completed successfully at 00:35 Sofia time. The publisher committed one grocery and four technology offers, with an exact API readback of 1/1 and 4/4. Both comparison checks passed. Three grocery and two technology SKUs still failed collection. [Scheduled job](https://github.com/Per5on/spestoslav/actions/runs/46197289501/job/141141263483)
- The independent live check returned HTTP 200 from `/ready`, found all five new offers by observation window, and passed both production comparisons with one comparable grocery product in Варна and one comparable technology product across five localities. The later API read showed three active grocery and ten active technology offers overall.
- Build 020 remains gated. The fuel snapshot, catalogue thumbnails and barcode reference routes still returned HTTP 404, and feedback availability returned false. The 020 candidate is a working tree based on the prior build 019 commit and has no exact-source hosted CI result. Next, prepare the candidate source and backend rollout for review, run hosted CI on that source, and verify the deployed routes and feedback.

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

### 2026-12-12 — Pre-publication plan after Preview 023

Verified live grocery readback for Велико Търново, corrected percentage matching locally, restored 942 technology price references or current quotes, and tested shopping-list vendor totals with quantities and partial coverage. Mobile tests, TypeScript and mocked rendering passed. Native Android verification remains open.
Before publication check password recovery, technical vendor barcode coverage, launcher logo, Минимарт presence, signing identity, fuel, feedback, technology renewal and store rebuild. Inspect repeated CI steps and test loaders. Keep release, signing changes involving secrets and production actions separate from local work.

### 2026-12-12 — Pre-publication evidence and open decisions

Work remains local on fix/preview-023-price-recovery. [Preview 023](https://github.com/Per5on/spestoslav/actions/runs/48970984511) already shipped both alpha.4 ABIs. Preserve 023. Proposed next sequence 024, 0.6.0-alpha.5, pending owner decision.

- Added the Android launcher image before the slogan and changed the recovery label in six locales. Signed-in change is absent. The local email-code routes in backend/app/mobile_auth.py are missing from the deployed OpenAPI specification. Verify deployment and controlled recovery separately.
- Retain scanning. ScanScreen reads internal then reference data. Neon preview/bgprices has four verified Techmart mappings outside the empty product barcode fields. The live barcode route resolved 6932554493271, 6932554493257, 8806097640226 and 6932554476281 to their phone models. Sample retailer HTML contained EAN/GTIN fields at Techmart, Zora, Technomarket and Technopolis. No conclusive result for Ardes, JAR or Plasico. Third-stage retailer search needs a model-checked index.
- Added exact Минимарт entity 207064349 to the local loader. 1 Dec dry aggregation found 371 labels and 705 category observations. 11 Dec found 374 labels across 20 settlements, 704 observations and none for Велико Търново. Full 11 Dec result was 75 categories and 18,550 observations. Neon has nine active Mini Mart branches, all in Sofia, and zero category rows. Reconcile addresses before enabling the expanded feed. No store or price writes.
- Technology has nine active offers for eight products. The bundled snapshot supports 942 products including dated references. The 1,000-product live catalogue points to Techmart. Expand exact model renewal and fill 58 gaps. [Daily checks](https://github.com/Per5on/spestoslav/actions/runs/48930002506) passed grocery and technology checks but failed fuel. KARAI validation produced 17 quotes for three grades. Live Велико Търново fuel snapshot had five products, ten stores and zero quotes. Verify Fuelo permission and key for full coverage. GitHub variable and secret metadata returned 403.
- Feedback availability returned false. Verify FEEDBACK_DELIVERY_ENABLED, provider, FEEDBACK_FROM and FEEDBACK_BREVO_API_KEY securely in Render. No feedback sent.
- Workflow still expects debug signing. Artifact download returned 403, so certificate was not independently inspected. Select an owner-controlled alpha signing key and pin its certificate before packaging. Different signing keys prevent in-place updates. Protect local receipts and lists. Android allowBackup is false in source.
- Local workflows reuse successful same-repository push or dispatch mobile verification on the exact commit before manual Android builds. Tested with [successful 023 run](https://github.com/Per5on/spestoslav/actions/runs/48970065366) and rejected an unknown SHA. Each isolated ABI still installs dependencies. Both SQLAlchemy versions retain pytest. Compile, inventory and lint run once. Daily source checks share setup and keep separate reports. Simulated failures in each source still ran all three and failed the job. Seven scripts share one TS loader.
- Local npm tests, strict TypeScript, Expo dependency check, YAML parsing and seven browser suites passed with Bulgarian OCR data. Loader tests passed four, skipped one needing disposable PostgreSQL. Hosted tests of the new changes and Android checks pending. No commit, push, deployment, or APK.

### 2026-12-12 — ACTIVE · Preview 023 follow-up held locally

Owner requested pre-publication logging and checks. See ACTIVITY_LOG.md for evidence and outstanding integrations. Extended browser workflow passed with the new password label, basket expansion, €5.50 changing to €6.75 on quantity increase, separate €1.00 partial subtotal, missing product and exclusion of out-of-town merchants. Scanner retained based on four confirmed product mappings. Logo, loader mapping and CI consolidation are local. Next engineering work is store reconciliation, backend recovery, fuel and technology renewal, feedback configuration checks, and private signing preparation. Owner approval remains separate for publication and packaging. No new build or production writes.

### 2026-12-12 — ACTIVE · Single-source pricing reassessment

Owner accepts attributable prices from one source including Fuelo and brochures. Keep product identity, location, units, validity, promotions and source dates. Live Sofia returned 9 mini_mart stores and 0 category offers. Scheduled Techmart scope on main is 9 SKUs. Live technology response was 9 offers across 8 products. Fuelo’s 12 December public table covered 29 of 30 chain-grade pairs for six supported chains, missing OMV LPG. Live Велико Търново fuel snapshot still had 0 offers. Scheduled run 48939596961 failed fuel and comparison steps. Feedback disabled and recovery routes missing in production. Isolated auth, Fuelo and loader tests passed 24, skipped one database test. No production changes.
Next local work is email-code recovery integration, Mini Mart address reconciliation, wider technology renewal and Fuelo ingestion with last-known-price retention. Verify feedback delivery and signing migration separately. Require approved rollout and scheduled readback before requesting APK approval.

### 2026-12-12 · Local verification for 024

Strict TypeScript and npm test passed. Seven browser suites passed before final directory grouping and quote additions. Targeted backend tests passed 50 with one PostgreSQL skip. YAML parsing, signing shell syntax and missing-key rejection checked. No APK built. Dec 11 archive yielded 374 Mini Mart labels, 373 linked, 704 category quotes and none for Велико Търново. Sofia API deduplication left 364 additions. Retained existing addresses for disputes 1006 and 1017. Techmart added four dated offers from 58 gaps, now 955 offers across 946 products. Six scheduled slots cover 1000 codes without guaranteeing quotes. Dec 12 Fuelo dry run returned 29 indicative chain averages across five grades, missing OMV LPG. No production writes, messages, pushes or deployment.

### 2026-12-12 · Owner decision for Preview 024 and later

The owner accepts prices from kolkostruva.bg, retailer listings, broshura.bg and Fuelo as already verified at source. One identified source is sufficient. Drop the earlier requirement for independent confirmation or a second matching quote. This includes indicative Mini Mart and technology offers. Use Fuelo first for fuel and KARAI as a fallback. A missing second source never blocks display or renewal.

Keep the source, observation date, applicable location, product model or pack, currency and promotion conditions. Show cached prices with their dates until refreshed. Label chain averages and sample offers as indicative. Continue checking import accuracy and app delivery. Release approvals and source access requirements remain in place.


## 20 December 2026 — Alpha.6 remediation and documentation reconciliation

- Reconciled the active branch `p3-a-remediation` at
  `9380630a652cf3dbb9a77ae60966e3213289ae28` with preview metadata
  `0.6.0-alpha.6`, sequence `025`.
- Verified ARM64 APK run 50632296912, artifact 17368608178
  (45,539,818 bytes; SHA-256
  `f894a51ee386735048f2418baad11a62cb2a8cb85858a89fa88637dd0ffee013`).
- Backend regression run 50630861220 passed. Mobile run 50642776668 passed strict
  TypeScript, unit tests, Expo checks/export and six browser suites, but failed the
  receipt workflow because the fixture uploaded without selecting a store. Since the
  app infers receipt category from the selected store, the test must select the synthetic
  grocery branch before upload.
- Receipt-category inference, migration/API exposure, app-open refresh and best-effort
  daily Android sync are implemented. Preview API deployment/migration is not done;
  no production deployment or database writes were made.
- Added `ALPHA_006_REMEDIATION_STATUS.md` as the consolidated task list and current
  handoff. Updated README, AGENTS, PROJECT_STATUS, CODEX_HANDOFF, CHANGELOG and
  FRONTEND_BRIEF pointers. Historical logs remain preserved.
- Next engineering action: fix the receipt browser fixture, push the test-only change
  and rerun Mobile verification. Preview API deployment and production operations
  remain separate approval gates.


### 2026-12-20 · Manual price intake and current CI

- Owner clarified the source instruction: do not create provider profiles; manually read
  Fuelo, Broshura and other source pages, then register the new price observations in
  Спестовник. No scraping, crawling, automated extraction or bulk copying.
- Added `scripts/import_manual_prices.py`, its JSON example and
  `docs/MANUAL_PRICE_ENTRY.md`. The importer is validation-only by default;
  `--apply` requires the publisher DB URL and explicit category approvals. It checks
  HTTPS provenance, timestamps, duplicate observations, validity windows, and
  product/retailer category matching before writing.
- Disabled scheduled source checks, Fuelo/KARAI collectors, Kolkostruva archive
  downloads and automatic publication workflows on `p3-a-remediation`. These changes
  are branch-only; `main` remains unchanged until review and merge.
- Backend CI run 50647156124 passed for SQLAlchemy 2.0 and 2.1, including the manual
  batch validation tests. Mobile run 50647156101 passed typecheck, unit tests and Expo
  export plus all browser suites except fuel. The remaining fuel failure was a stale
  assertion expecting the fallback label on current station prices. Corrected in
  commit `982e7c3`; Mobile run 50647460098 is pending.
- No manual price batch has been published. No production database, API deployment or
  production workflow was changed.


## 30 December 2026 — Fresh project guide and Build 27 handoff

- Added [Fresh project guide](FRESH.md) as the primary continuation reference for the active `spestoslav-fresh` branch. It consolidates development stages, product/engineering principles, branch and environment rules, versioning, per-build process, verification gates, production steps and the Build 27 handoff.
- Kept `CHANGELOG.md` separate for user-visible changes by build. The guide links to the existing activity, communication, status, Alpha.6 and handoff records rather than replacing their detailed evidence.
- Updated the repository README and AGENTS instructions to direct future sessions to `docs/FRESH.md` first.
- Verified that the new guide and both pointers are present on `spestoslav-fresh`. Documentation-only commits: `1dc07453d858de5b1d5316e99314ba355df702e8`, `dc9f1c3b7c5edb25177fc0dc9c6717547bf5abef`, `2c05e4876f867d5238912a9a6da0bf7f810b253d`, `cff68fce66453653d388aaa85e782e93b5bd2c31`.
- No application code, database, service, workflow schedule, production data or APK was changed or built.
- Historical next-step note at the time of this 30 December entry: SNG inclusion was still awaiting an owner decision. **Superseded on 31 December 2026:** the owner approved inclusion of IQ Card entries for Варна, Добрич and Шумен with `THIRD_PARTY_DIRECTORY` provenance. Continue from the corrected Build 27 handoff in [FRESH.md](FRESH.md), using the Build 26 source baseline.



## 30 December 2026 — historical documentation archived

- Moved 32 superseded top-level documents into `docs/archive/`, preserving their contents and Git history. The archive now also contains the earlier preview records already stored under `docs/archive/previews/`.
- Archived obsolete preview plans/handoffs, dated audits and reviews, historical status snapshots, old topology/feed setup notes and the earlier development changelog. The root `CHANGELOG.md` remains in place as the active release changelog.
- Added `docs/archive/README.md` to explain that archived records are for history/audit and are not current instructions.
- Updated `docs/FRESH.md` to point to archived historical handoffs. Verified that the old top-level paths are gone, the archive files exist, and the root changelog remains.
- No source code, database, service, workflow or APK was changed. Branch checkpoint after the archive move and guide-link update: `0131314c0d0b07b9947f0c6a1ab3c059179b72d8`.



## 31 December 2026 — Build 27 handoff corrections and owner decisions

- Corrected the primary handoff in [FRESH.md](FRESH.md): `spestoslav-fresh` remains the permanent working and release branch; Build 27 restarts from the exact Build 26 source commit `2049033a42019a8333e4db980546dbc208e8035d` because the previous Build 27 candidate was rejected.
- Recorded the approved BENITA scope: retain the existing official-directory rules, exclude BENITA 17 while officially under repair, and retain BENITA 22, 25 and 37 even when canonical locality mapping is missing, preserving textual locality information.
- Recorded the SNG inclusion decision: include IQ Card directory entries for Варна, Добрич and Шумен with `THIRD_PARTY_DIRECTORY` provenance; these are not operator-confirmed records.
- Reconciled the changelog to Build 26 as the current baseline, corrected links to archived historical documents, and removed the obsolete README shortcut to the archived audit.
- These are documentation-only corrections. No application code, database, production service, workflow, branch checkout, merge, APK or release artifact was changed or produced. No tests were run as part of this documentation update.
- Next: implement and test Build 27 from the Build 26 source baseline on the agreed Fresh working line. Ask the owner before acting whenever scope or target is unclear; do not make independent assumptions.


## 31 December 2026 — Build 26 local verification and browser harness diagnosis

Checks were run by the owner in the temporary detached worktree
`spestoslav-build26-check` at source commit
`2049033a42019a8333e4db980546dbc208e8035d`. The permanent Fresh checkout and
branch were not changed.

### Passed

- Mobile `npm ci`, `npm run typecheck`, and `npm test` (exit code 0).
  The full unit script reported successful model, dependency, barcode, search,
  font, grocery grouping, comparison, vendor totals, cache, receipt, category,
  sync, catalogue, category-price, network, error and thumbnail checks. The
  ARM64-only configuration error printed during preview-metadata testing is an
  expected negative assertion; that test reported passed.
- `npx expo install --check`: dependencies up to date.
- `npx expo export --platform android`: successful Android JavaScript export.
- Backend `PYTHONPATH=. pytest -q`: 225 passed, 11 skipped, 1 warning, using
  Python 3.13 and SQLAlchemy 2.1.10 in the temporary worktree.
- Inventory validator: 1,597 seed branches, 33 registered retailers, 26
  represented retailers, 5,291 canonical localities, zero duplicate branches.
  The owner explicitly excluded the single unmatched locality from verification;
  it is not treated as an outstanding defect.

### Skips and unverified checks

- Ten backend tests require a disposable PostgreSQL database; one OCR fixture
  requires Bulgarian Tesseract data. Neither was run. No shared or production
  database was used.
- Local Android APK/native assembly was not run.
- Browser suites did not execute because the fixture API exited during startup.

### Browser harness failure

The intended runner is `mobile/scripts/verify-browser.py`. It generates local
synthetic assets, starts `backend/tests/scenario_api.py` on port 8774 and a
static web server on port 8775, then runs seven suites: legal, menu, network,
preview007, fuel, toolbars and workflows.

The API startup traceback points to `backend/tests/preview007_fixtures.py`,
where image attachment expects exact-name products `SIM Мляко 1 L` and
`SIM Олио 1 L`. The milk lookup returns `None`. Inspection of
`backend/tests/scenario_api.py` shows it imports the grocery catalogue and
creates synthetic oil, bread and rice, but not synthetic milk. Neither exact
`SIM` product name exists in `data/`. This is a missing synthetic fixture
dependency, not evidence of a grocery-refresh defect. All seven browser suites
remain **not run**, blocked before browser execution. No fixture or application
source was changed.

Fuel test intent was rechecked and must remain distinct: the station-price
browser test explicitly selects **Бензин 95** and asserts `1.45 €/L`; the
online-offer test leaves the default **Автогаз** selected and asserts the LPG
offer at `1.87 €/L`. These are separate intended test paths.

### Dependency audit backlog

The `npm ci` summary reported 20 vulnerabilities (15 moderate, 4 high,
1 critical), while `npm audit --omit=dev` reported 35 (30 moderate, 4 high,
1 critical). The difference remains unexplained. `npm ls` confirmed affected
installed dependency paths for `cross-spawn`, `glob`, `js-yaml`,
`minimatch`, `node-forge`, `tar`, `terser`, `ua-parser-js` and `ws`
under Expo CLI/Metro, React Native and React Native Web trees. Reachability in
the shipped Android runtime has not been established. No automatic audit fix,
package upgrade, lockfile edit or Expo upgrade was made. Owner approval already
places a compatibility-aware security review on the Build 27 backlog.

The mobile Android web export generated `mobile/dist` inside the disposable
worktree; browser evidence and logs were written to
`/tmp/spestoslav-build26-browser`. No application source, lockfile, database,
production service, workflow schedule, branch pointer or APK was changed.


## 31 December 2026 — Build 26 CI evidence review and shared browser-fixture correction

- **Android APK:** workflow run [52780646667](https://github.com/Per5on/spestoslav/actions/runs/52780646667) used exact Build 26 source SHA `2049033a42019a8333e4db980546dbc208e8035d` on `build27/implementation`. All build, signing, ARM64-only native-library inspection and upload steps succeeded. Artifact `Spestovnik-0.6.0-build26-arm64-v8a`: 14,617,430 bytes; GitHub artifact SHA-256 `8ab8160906696b44a88d60bf4fb073b69c316fb466b77ae0fc49082af8dfcf86`.
- **Backend hosted CI:** run [52779814962](https://github.com/Per5on/spestoslav/actions/runs/52779814962) completed successfully for both SQLAlchemy 2.0 and 2.1 jobs: each reported 235 passed, 1 skipped and 1 Starlette/httpx deprecation warning. The 2.0 job also passed compileall, Ruff and inventory validation; those three steps were skipped in the 2.1 job by workflow conditions, while its pytest step passed. This run was associated with the PR #53 merge result, not an isolated checkout of the exact Build 26 SHA.
- **Mobile hosted CI:** run [52779814785](https://github.com/Per5on/spestoslav/actions/runs/52779814785) passed `npm ci`, strict TypeScript plus unit tests, Expo dependency validation, Android JS export and browser environment installation. The checkout was PR #53 merge commit `13a27d4989a35635386557ece76b4c89d4dd407a`, not the exact Build 26 SHA. The browser runner then exited during API fixture startup with `ProductImage.product_id = product.id` because `SIM Мляко 1 L` was absent. None of the seven Playwright suites ran; this is a fixture startup blocker, not seven application failures.
- **Exact Build 26 local evidence:** the detached baseline worktree passed mobile typecheck, unit tests, Expo dependency check and Android JS export; backend pytest passed 225 tests with 11 documented environment skips and one Starlette/httpx deprecation warning. Inventory validation passed with the owner-directed unmatched locality excluded from further verification. No shared or production database was used.
- **Correction:** on the Build26-derived candidate branch `build27/rebuild-from-build26`, commit [76618416648fe5f818c8ddc7a6f2922d97274c85](https://github.com/Per5on/spestoslav/commit/76618416648fe5f818c8ddc7a6f2922d97274c85) restores the barcode-backed synthetic milk product, keeps bread as a separate local-only product, and registers both with `GroceryIdentity`. Existing milk-price and national-offer fixture loops now resolve to milk again. The existing browser assertions remain unchanged.
- This is a **shared test-harness invariant for all future builds**, not a Build27-only exception. `spestoslav-fresh` already carries the explicit milk identity fixture. `main` currently seeds a milk-named product but lacks the explicit `GroceryIdentity` registration; carry the complete invariant to `main` when that line is next updated. No main-branch change is included here.
- **Build 26 verification status:** APK packaging/ABI evidence is green; local backend/mobile checks are green with the skips/warning above; hosted backend matrix is green on the PR merge result. Browser regression remains unverified until the corrected candidate's CI executes the suites. No new APK build, merge, production write or deployment was performed.


## 31 December 2026 — shared browser fixture correction carried to Fresh

Applied the approved local-only fixture identity correction to the permanent `spestoslav-fresh` branch in commit `0278e24b147efa1fc9cfe53ad8e5117415ce2db0`. The barcode-backed `SIM Мляко 1 L` remains distinct from `SIM Хляб 500 g`; milk, bread, oil and rice are all registered with explicit `GroceryIdentity` rows using `LOCAL_SIMULATION` provenance. The existing browser assertions were not changed. The equivalent invariant is required in every future build and must be carried to `main` when the Build26-derived line is transposed; `main` was inspected and remains unchanged. This source change has not yet been locally executed or hosted-tested, so the browser suites remain unverified.


## 1 January 2027 — coordinated mobile dependency remediation and Android export

- Updated the mobile dependency override set as a coordinated compatibility change, not a tar-only patch. The committed set covers Expo, React Native, Expo Font, `cross-spawn`, `ua-parser-js`, `terser`, nested `js-yaml` and `ws`, and `tar@8.2.4`; `package-lock.json` was regenerated and dependencies installed under Node `v24.24.0`.
- Verified the installed Expo CLI dependency tree resolves `tar@8.2.4`. `npx expo install --check` and `npx tsc --noEmit` passed. The full `npm test` command chain completed; all listed test scripts reported success. The preview-metadata script emitted the intentional ARM64-only rejection when exercising a 32-bit ABI, then reported its checks passed. The owner clarified that this rejection is the required rule; no code change was requested.
- `npx expo export --platform android` completed successfully, bundling 818 modules and processing 112 assets. Expo reported one 3.04 MB Android Hermes bundle and 7.32 KB metadata file. A subsequent filesystem listing confirmed both exported files exist.
- The latest `npm audit --omit=dev` result after the dependency update was 26 moderate vulnerabilities and no high-severity findings. Remaining findings are not considered resolved: the advisory paths and shipped-runtime reachability still require review and an explicit residual-risk decision.
- Committed as `cbd372eb43604520c5f99306fd80af1c209d90d4` (`fix: update dependencies`) on `spestoslav-fresh`. The first push was rejected because the remote had advanced; the owner fetched, reviewed the divergence, rebased the local dependency commit onto remote `50452b7`, and successfully pushed the resulting commit. Local HEAD and origin were subsequently confirmed at `cbd372e`; tracked files were clean.
- Untracked local items `../backup-tar8-20270101-163614/` and `../tatus --short` were left untouched.
- A read-only GitHub check for push-triggered workflow runs and commit statuses on `cbd372e` returned none. Do not claim hosted CI passed for this commit.
- No APK/native assembly, database operation, production deployment, merge to `main`, price publication or release was performed.

**Next:** complete the remaining Build 27 scope and browser regression; obtain exact-commit hosted CI evidence; review/accept the remaining npm advisories; then use the approved GitHub Actions APK workflow, verify the artifact and SHA-256, and report physical-device acceptance separately.


## 1 January 2027 — consolidated owner corrections and Build 27 handoff

- Reconfirmed the sole active commit branch is `spestoslav-fresh`; Build 26 is its baseline history, not a separate working branch. Do not commit Build 27 work to `build27/rebuild-from-build26`.
- Corrected price-source semantics: collection is manual field work. Visit source pages, read offers and register/transcribe observations in Спестовник with source URL and observation/expiry metadata. No scraping, crawling, automated extraction or bulk-copying. Fuelo is the fuel-price source. See `docs/MANUAL_PRICE_ENTRY.md`.
- Initial UpHours decision recorded a monthly review and visible review date. This was later superseded by the 1 January owner correction: retain internal source provenance, do not display a review date, and do not expire schedules solely by age.
- Reconfirmed selector scope: remove EV and Метан; retain BENITA/SNG directory records independently. BENITA 17 remains excluded while under repair; BENITA 22/25/37 remain included without canonical locality IDs while preserving textual locality. SNG IQ Card entries for Варна, Добрич and Шумен remain with `THIRD_PARTY_DIRECTORY` provenance.
- Reconfirmed Level A locality handling: preserve source locality/settlement text and municipality/region context when canonical locality IDs are missing; do not discard such stations or claim an exact locality match from ambiguous region-only data. Surface the match level/provenance.
- Reconfirmed app identity and naming: display name Спестовник; artifact branding Spestovnik; repository `Per5on/spestoslav`; Expo slug `spestoslav`; Android ID `bg.spestoslav.alpha`; Build 27 target `0.6.0`, build/versionCode 27, ARM64-only, no alpha suffix.
- Reconfirmed feedback settings without secrets: Brevo configured; sender and recipient `ivyovchev@gmail.com`; delivery remains disabled pending separately approved controlled test.
- Build 27 packaging explanation: current `mobile/preview.json` remains build 26; product changes/data reconciliation are not complete; exact-tip hosted verification is absent. Metadata must only advance when the implementation is accepted; CI, APK assembly/artifact inspection and physical-device acceptance are separate evidence gates.
- No code, data, database, deployment, workflow, metadata or APK changes were made in this documentation/pre-check session.


## 1 January 2027 — Build 27 UI fixes and price-check workflow correction

- Working branch confirmed from the live Git ref: `spestoslav-fresh`. The branch tip before these changes was `2bd4629c0e5d3373a49ea02e3441a12d5aeadfea`.
- Removed the locality-based `Магазини` vendor panel beneath the catalogue search in `mobile/App.tsx`; the separate `Търговски обекти` directory and its navigation remain untouched. Commit: `4a090faae7c1575037da62d7432adddbc0e5d998`.
- Changed the header basket icon to the theme-aware secondary accent using the existing `useUI().color` resolver; added a browser assertion in `mobile/scripts/test-browser-toolbars.py`. Commit: `d46f1d8b1d1d90cd09c862910c3cc7b5870cfc55`.
- These changes were made directly on `spestoslav-fresh`. Hosted CI and browser execution for the resulting exact tip have not yet been checked; do not call the assertion passed until it runs.
- Owner correction: the requested price-check behavior is a **weekly in-app reminder for the automatic price-check routine**, not manual weekly price transcription. Fuelo is the fuel-price source. The reminder, automatic source-check mechanism, legacy manual importer and publication are distinct; implementation status remains to be verified. No disabled workflow was re-enabled and no prices were collected or published.
- UpHours remains the verified working-hours source. The current app screen has three nationwide category links and chain counts, but still lacks the required bundled branch-level schedules. The 20 December batch is branch-specific Велико Търново data from retailer pages, not an UpHours-verified nationwide dataset. Do not relabel it as UpHours data or present branch-specific hours as chain-wide. No review date is shown and schedules do not expire solely by age.
- No database writes, production deployment, merge to `main`, APK build or publication was performed.

## 1 January 2027 — merchant directory pagination, BENITA/SNG and Level A

- Added API-side category and retailer filters to `/api/v1/merchant-directory`, plus a retailer-options list. The mobile directory now exposes category and retailer filters before the existing 100-row pagination, so Zora can be reached directly. Commits: `cb46f0528865ccdd54175644962a95083aa7d1ac`, `8ec4d985b536bb046ec8008811ce8f4c68e07e8b`.
- Added 30 BENITA and 3 SNG records to `data/store_branches_seed.csv`, the source registry and the offline merchant snapshot. BENITA17 remains excluded. BENITA source is its official locator; SNG uses the IQ Card directory and retains `THIRD_PARTY_DIRECTORY` provenance. Commits: `27eb88a9918d07214184f13b6a043986388d390b`, `331fd2e1e0f3547ef97046cd0c3a5b0e10aa6da9`, `0a6a560de9f02547fb87c34a6ed85574cf391e25`.
- Added `locality_match_scope` to the seed. Nine BENITA branches retain source-text locality context with no canonical locality ID; the importer preserves nullable locality IDs and the API now uses an outer join so these rows remain visible. SNG's three records remain third-party directory rows. Commits: `3d8abf51f22b34901409fb485eaf13006241ea0e`, `e13c8d17eaeeb85d3a8bfa9da6d365cb1a2f02bc`, `f80c94e4acdb6d0ba0c75a6953980e572f7ec6fe`.
- Backend test and inventory-validation workflow passed on commit `85e24f75e9c28d17665c9083d59a4b0635b993df` (run 53172128562). Mobile type-checking, unit tests and Android JS bundle export passed on that code state. Browser verification found two assertion issues caused by the new retailer filter controls; the assertions were corrected in `1d89f0dfee81897b54718116f35468a62cd0a5c2` and `73bbafbd71c61fae4ea4b8b63e07b7c8ba6099c5`. Latest mobile run 53172529852 is queued; do not mark browser verification green until it completes.
- Working-hours limitation remains explicit: the current screen is still a three-category UpHours link directory, not the required nationwide bundled branch-level schedule dataset. No visible review date or age-based schedule expiry is permitted.


## 1 January 2027 — remaining Build 27 pre-build checks

- **SQLite locality-search performance:** reviewed the `/api/v1/localities` query path and relevant locality/branch indexes. A synthetic SQLite fixture scaled to 5,291 locality rows and 1,597 branch rows was benchmarked over 31 executions per search term. Median latency was 8–9 ms and P95 was 8.5–12.3 ms for the tested Bulgarian/Latin terms. The plan used the inhabited-locality and active-branch indexes, with a temporary B-tree for ordering; contains matching still scans eligible localities. This is preliminary synthetic evidence only: the repository's actual SQLite fixture/data and complete endpoint path were not benchmarked, so the performance check remains OPEN.
- **npm security:** after the coordinated dependency update, the latest `npm audit --omit=dev` result was 26 moderate and zero high findings. No fresh registry audit or package-by-package advisory/reachability review was possible in this diagnostic session. Runtime reachability and explicit residual-risk acceptance remain OPEN. No further dependency changes or automatic audit fix were applied.
- **Feedback:** confirmed the About-to-Feedback navigation, client availability gating, backend validation, fixed-recipient handling, rate limiting and mocked Brevo/SMTP success/failure tests. `FEEDBACK_DELIVERY_ENABLED` remains false. No live email was sent; controlled delivery verification remains OPEN and requires separate owner approval.
- **Weekly price-check reminder:** searched the mobile app/workflow implementation; no weekly in-app reminder implementation was found. It remains OPEN. Fuelo remains the agreed fuel-price source. No collector, scheduled check or publication workflow was enabled.
- **Build acceptance:** no Build 27 APK/native assembly, artifact/SHA-256 inspection or physical-device acceptance was performed. Build metadata remains at Build 26 until implementation acceptance. No database, production service, deployment, price publication or release action was performed.
- **Repository changes:** this diagnostic pass made no application-source changes. This entry records verified findings and explicit limits; it does not mark the remaining checks complete.

**Resume point:** use the real SQLite fixture/data for the locality endpoint plan and timing; complete advisory-by-advisory npm review with runtime/tooling reachability; obtain approval before any controlled feedback email; implement and test the weekly in-app reminder; then finish exact-tip hosted checks and the separately approved APK/device gates.


## 1 January 2027 — follow-up inspection: price-check scheduling boundary

- Inspected `mobile/app.json`, `mobile/app.config.js`, `mobile/src/catalog/backgroundSync.ts`, `mobile/src/catalog/useCatalog.ts`, `mobile/src/navigation/OverflowMenu.tsx`, `mobile/src/navigation/menu.ts`, `mobile/src/i18n.ts`, and `.github/workflows/daily-price-checks.yml`.
- The existing Expo background task is specifically a **daily catalogue sync** (`spestovnik-catalog-sync`) and refreshes catalogues for the saved locality. It is not a weekly price-source check and must not be relabelled or reused as one.
- The app currently has no local-notification dependency, notification permission/configuration, reminder UI or weekly reminder scheduler. `app.json` explicitly blocks Android VIBRATE; no notification behavior should be assumed.
- The GitHub Actions daily price-check workflow is manually dispatchable but its main check job is explicitly disabled with `if: false`. Its script/report artifacts do not establish an active automatic source-check service. No workflow was enabled or dispatched.
- **Implementation boundary:** the approved weekly in-app reminder is a reminder to the owner/user about the automatic price-check routine. It must remain separate from source collection, daily catalogue sync, manual transcription/import and price publication. Adding a local reminder requires an explicit notification UX/permission path and Expo-compatible native configuration; it must not start a collector or publication job.
- No code, dependency, Android permission, workflow, service or production setting was changed during this inspection.


## 1 January 2027 — price-check schedule and offline retry clarified

- Owner confirmed the fixed in-app reminder schedule: **Monday at 07:00 EET**. No user-configurable day or time.
- Owner clarified offline behavior: if the device is offline at the scheduled time, it must automatically run the **price-source check** when connectivity returns. A client refresh of already-published prices is not an acceptable substitute.
- Re-inspected the active branch implementation. There is no mobile notification package, notification permission/configuration, reminder scheduler, or connectivity-triggered price-check flow. The existing Expo background task is catalogue synchronization only.
- .github/workflows/daily-price-checks.yml keeps its source-check job explicitly disabled (if: false). The check script does not implement the approved source policy: fuel currently calls KARAI (https://karai.bg/api/fuel-prices), while grocery/technology collectors fetch retailer pages and parse their content. This must not be enabled or reused for the requested workflow.
- The current scripts/refresh_live_prices.py also imports those same collector paths; it is not a Fuelo connector. Existing project history records that Fuelo API access requires a key not available at the time. No authenticated Fuelo integration or backend endpoint for requesting a real source check is present in the inspected code.
- Therefore the reconnect requirement is accepted, but implementation is blocked at the source-service boundary: first establish an authorized, documented Fuelo integration and server-side check endpoint; then implement a durable pending-check/retry contract for the mobile app and Monday 07:00 EET reminder. A retry must be idempotent and must not publish prices unless the separately approved publication path is invoked.
- No application code, dependency, lockfile, notification permission, workflow enablement, source collection, price publication, database, production service, or APK was changed in this inspection. The finding is recorded as a blocker, not as completed functionality.


## 1 January 2027 — correction: Fuelo is manual visit–see–record

- Owner corrected the interpretation of the weekly fuel-price task. **No Fuelo API connection, API key, adapter, scraper or automated data collector is required or wanted.** The authoritative project policy already states that Fuelo is a manual-observation source: visit the public Fuelo site, inspect displayed station prices, and enter observations into Спестовник.
- The task covers the **entire fuel chain across localities**, not only the currently selected locality. It is not a locality-scoped app refresh and does not mean checking only stations near the user.
- Fixed schedule remains Monday 07:00 EET. If the device is offline at the scheduled time, the task remains pending and is surfaced automatically when connectivity returns. The user then carries out the visit–see–record process; the app must not scrape or auto-import Fuelo data.
- The prior entry's claim that implementation is blocked on an authorized Fuelo API integration was incorrect and is superseded. The separate KARAI collector is not the Fuelo workflow and must not be substituted for it.
- Repository evidence: `docs/archive/PRICE_SOURCE_AND_FRESHNESS_REMEDIATION.md` explicitly says Fuelo is manual-observation only and prohibits API calls, scraping, automated collection and scheduled Fuelo collection. `scripts/import_manual_prices.py` is a generic CLI importer, not a mobile station-price entry screen. The mobile tree currently has no dedicated visit–see–record workflow or weekly reminder implementation; these remain the actual app tasks to assess and implement.
- Corrected `data/price_source_registry.csv`: removed the misleading Fuelo API documentation URL and replaced the stale adapter-ready status with `MANUAL_VISIT_SEE_RECORD_ONLY`.
- No Fuelo API, external collector or publication process was enabled. No price data or production state was changed.
