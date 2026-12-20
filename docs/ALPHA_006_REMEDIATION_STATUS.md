# Alpha.6 Preview 025 — remediation status and handoff

**Last reconciled:** 20 December 2026  
**Repository:** `Per5on/spestoslav`  
**Active branch:** `p3-a-remediation`  
**Latest application/test revision:** `982e7c33243c964706327f9523af0122b09f9479` (subsequent commits are documentation/workflow-only; automatic source collection is disabled on this branch).  
**App metadata:** `0.6.0-alpha.6`, preview sequence `025`, Android package `bg.spestoslav.alpha`  
**Project state:** ACTIVE — physical-device acceptance is verified; automated receipt regression and preview/data acceptance remain open.

This is the consolidated current task list. It supersedes older "current" checkpoints in
`PROJECT_STATUS.md`, `CODEX_HANDOFF.md`, `ACTIVITY_LOG.md` and
`PROJECT_COMMUNICATION.md`. Those files remain historical evidence; do not treat their
November/12 December next-actions as current. The approved visual reference is
[UI_DESIGN_SPEC.md](UI_DESIGN_SPEC.md), not the older Preview 005 brief.

## 1. Current candidate and evidence

### Candidate identity

- `mobile/preview.json`: sequence `025`, version/label `0.6.0-alpha.6`,
  `androidVariant: hybrid`.
- `mobile/package.json` and lockfile root version are `0.6.0-alpha.6`.
- Android package: `bg.spestoslav.alpha`; minimum Android SDK: 29.
- Current APK workflow explicitly builds and verifies **ARM64 only**. The preview
  metadata still says `androidVariant: hybrid`, which normally denotes both ARM ABIs
  in the metadata helper. This is a packaging-metadata inconsistency to resolve before
  the next numbered build; do not describe the current APK as hybrid.

### Verified artifacts and checks

| Item | Exact evidence | Result |
|---|---|---|
| ARM64 APK | [GitHub run 50632296912](https://github.com/Per5on/spestoslav/actions/runs/50632296912), artifact [17368608178](https://github.com/Per5on/spestoslav/actions/runs/50632296912/artifacts/17368608178) | Built successfully from the Alpha.6 app source. APK size 45,539,818 bytes. All native libraries are under `arm64-v8a`; no ARMv7 libraries. SHA-256: `f894a51ee386735048f2418baad11a62cb2a8cb85858a89fa88637dd0ffee013`. |
| Backend regressions | [GitHub run 50630861220](https://github.com/Per5on/spestoslav/actions/runs/50630861220), commit `c2815a599205ddeb8bd602906b58db55d84f09e4` | Passed, including receipt-category API and migration regressions. |
| Mobile verification | [GitHub run 50647156101](https://github.com/Per5on/spestoslav/actions/runs/50647156101), commit `ce46f631b19baa2cfa658e27487fdf9939577aff` | Strict TypeScript, unit tests and Expo Android JS export passed. Receipt workflow passed end-to-end, including OCR, item review, price submission, moderation and deletion. Legal, menu, network, Preview007 and toolbar suites passed. Fuel suite reached live fixture prices but failed on a stale assertion expecting the fallback label `Последна цена`; current station prices correctly omit that label. Corrected in `982e7c3`; [new run 50647460098](https://github.com/Per5on/spestoslav/actions/runs/50647460098) is in progress. |
| Receipt browser failure | Job `156266485191`, step `verify-browser.py` | The old fixture uploaded without selecting a store, so the app correctly left the receipt unclassified and hid item review. **Fixed in commit `35d88b3c5132ae7e7be06b159e76ca858e82cefa`** by selecting `Храни · Симулация A · Тестова улица A` before upload. Follow-up Mobile verification run [50644063320](https://github.com/Per5on/spestoslav/actions/runs/50644063320) completed with a second test-only failure: OCR produces multiple unmatched items, each with its own `Провери реда` button, so the global exact locator is ambiguous. The store-selection part passed. The global review locator was corrected to `.first.click()` in commit `a1064eb`; the subsequent Mobile run passed the receipt workflow. Do not change app behaviour. |

### Implemented in the current branch

- Receipt category is inferred from the selected store's retailer category.
- The inferred category is snapshotted on `ReceiptScan.category_code`, with migration/backfill,
  list/detail API exposure, category-aware product selection and receipt filters.
- App-open/foreground refresh is present. Android background catalogue refresh is a
  once-per-local-day best-effort task after 07:00 local device time; Android may defer it.
- Alpha.6 layout refinements, persistent category groups, removal of the obsolete manual
  catalogue refresh control, and receipt category filter selection styling are present.
- Physical Android acceptance of the Alpha.6 ARM64 APK is **verified by user confirmation** (20 December 2026). This closes the physical-device acceptance task; device model, OS version and individual test observations were not separately recorded in this handoff.
- The three-dot menu still lacks `Работно време`; this is deliberately deferred and tracked
  in [issue #45](https://github.com/Per5on/spestoslav/issues/45).

## 2. Priority work remaining

### P0 — close the current remediation gate

1. **Correct the browser fixture.** Select the synthetic grocery branch
   `Симулация A · Тестова улица A` in the receipt draft before uploading
   `simulation-receipt.png`. Confirm the receipt returns `category_code=groceries`,
   renders the review button, and completes product selection, price submission,
   moderation and deletion.
2. **Rerun Mobile verification on the exact new commit.** Follow the next failure, if any,
   from its actual log. Do not change app behaviour merely to satisfy stale selectors.
3. **Run final cross-checks on one exact source revision.** Record mobile strict typecheck,
   unit suite, browser suites, Expo Android export, backend migration/API tests and APK
   evidence separately. Do not call the release gate complete until the browser workflow
   is green.

### P1 — preview API and data acceptance (approval-gated)

4. **Preview API migration/deployment.** Receipt-category migration and API changes are
   committed but are not deployed to `spestoslav-api-alpha`. The Render preview service
   has auto-deploy disabled. Deploying the API and applying its migration require explicit
   approval. Production service/database remain out of scope.
5. **Database target — partially verified.** Production run [#50](https://github.com/Per5on/spestoslav/actions/runs/50639359898) wrote 2 grocery and 8 technology offers using `PRICE_PUBLISH_DATABASE_URL`, then read back all 10 exact offers through the production API. The production Render API service is configured on `main` and has `DATABASE_URL`. This functionally verifies that the publisher and production API use the same readable database for those writes. It does not expose or independently certify the Neon project/branch/database/role labels. The Alpha preview service also has `DATABASE_URL`, but its live deploy is stale (commit `28ec2a3`, 107 commits behind current branch head) and has not received the receipt migration. Do not copy connection strings or secret values into chat or docs.
6. **Price retention/fallback — open.** The current main-branch price publication run #50 successfully published and API-verified 2 grocery and 8 technology national offers. Its fuel refresh failed with `ValueError: No usable fuel source`; Fuelo approval/credentials were unset, and the KARAI source was unavailable to that run. The separate source-check run [#34](https://github.com/Per5on/spestoslav/actions/runs/50507840070) had found 17 KARAI fuel observations across 6 chains on 19 December. Existing national offers are filtered by `valid_until`, so the failed refresh must be addressed before those values expire. The Kolkostruva daily importer exists only on `p3-a-remediation`; there is no corresponding active workflow on `main`, and no production import evidence is recorded. The comparison checker returns success when no comparable sample exists; this is correctly informational. The four-hour workflow already marks the diagnostic non-blocking. The daily workflow was also corrected to make comparison diagnostics non-blocking. Following the source-use instruction, branch commits now disable scheduled automatic price-source checks, archive downloads, and automated price publication workflows; production/main is unchanged. Publication integrity checks remain blocking when the manual importer is explicitly used. No governmental-source fallback is demonstrated by current workflow evidence.

### P2 — separate product/data backlog

7. **Physical Android acceptance — VERIFIED.** User confirmed Alpha.6 ARM64 physical-device acceptance on 20 December 2026. No further device acceptance action is pending. The device model, Android version and detailed observations were not separately recorded; retain this limitation in release evidence.
8. **Retailer working hours.** After remediation is closed, implement the deferred
   `Работно време` menu entry and branch-hours experience from official sources, with
   provenance, special-date exceptions, stale-data visibility and monthly refresh on the
   6th. See [issue #45](https://github.com/Per5on/spestoslav/issues/45) and
   [Phase 3 plan](PHASE_3_SYNC_AND_WORKING_HOURS_PLAN.md).
9. **Broshura and other source onboarding.** Manual intake is now implemented as `scripts/import_manual_prices.py` with schema template `data/manual-price-batch.example.json` and instructions in `docs/MANUAL_PRICE_ENTRY.md`. It accepts only pasted JSON observations, validates HTTPS provenance, timezone-aware observation/expiry, category-specific maximum validity (fuel 24h; grocery/technology 31d), duplicate rows, and active product/retailer category matching. It is dry-run by default; `--apply` requires the existing publisher DB URL and explicit category approvals. Automated scheduled source checks, Fuelo/KARAI collectors, Kolkostruva archive downloads, and price-publication workflows are disabled on `p3-a-remediation` until the manual path is validated. These workflow changes are branch-only. The existing schedules on `main` remain unchanged until this branch is reviewed and merged. No production workflow or database was changed. The importer and its validation tests passed the backend matrix in [run 50647156124](https://github.com/Per5on/spestoslav/actions/runs/50647156124) for SQLAlchemy 2.0 and 2.1. The Mobile browser run is pending separately. No manual price batch has been published.
10. **Inventory reconciliation.** Issue #14 and the five-store PR #15 import remain a
    separate lane. Revalidate the candidate rows and current database baseline before any
    import; no shared/production import is authorized here.
11. **Receipt orphan audit.** Keep it report-only and read-only until age, object scope,
    database references and in-flight upload handling are proven. No cleanup/deletion.
12. **Feedback delivery.** Treat provider configuration and a controlled inbox delivery
    test as separate from UI/API fixture checks. Do not claim live delivery while the
    production availability endpoint is false or the provider is not verified.

### Source-use rule

- Source acquisition is manual: visit the provider page, read the displayed price, and enter the observation into a batch. Do not create provider profiles; the instruction is to register prices in Спестовник, not register accounts on source sites.
- No scraping, automated extraction, crawling, undocumented API use, or bulk copying from Fuelo, Broshura, or other provider sites.
- Preserve the exact source URL and observation/expiry timestamps. Never invent prices or extend validity to compensate for missing refreshes.
- The manual importer is validation-only by default. Publishing requires explicit `--apply`, publisher DB configuration, and category approvals.

## 3. Approval boundaries

- No production database writes, production publication, merge to `main`, Render production
  deployment, database rename or destructive cleanup.
- Preview API deployment and migration need separate approval.
- A replacement APK, signing changes, distribution or Google Play publication need the
  applicable separate approval. The existing ARM64 artifact is an internal preview artifact.
- Keep secrets out of source, logs, handoffs and chat.
- Preserve the Alpha.6 layout; do not restore an older layout or invent navigation.

## 4. Documentation reconciliation

| Document | Current treatment |
|---|---|
| `UI_DESIGN_SPEC.md` | Canonical Alpha.6 visual reference. The `Работно време` design requirement remains deferred under issue #45. |
| `PROJECT_STATUS.md` | Update its opening checkpoint to this document; older entries are historical. |
| `CODEX_HANDOFF.md` | Large historical handoff. This file is the current compact handoff; old Preview007/alpha2M instructions are not current. |
| `ACTIVITY_LOG.md` / `PROJECT_COMMUNICATION.md` | Append this reconciliation and future verified changes; do not rewrite old evidence. |
| `CHANGELOG.md` | Add Alpha.6 as the current preview; relabel the old alpha2M "Upcoming" entry as historical. |
| `FRONTEND_BRIEF.md` | Preview 005-era content is superseded by `UI_DESIGN_SPEC.md`; do not use its old tab/language/menu details as current. |
| `PHASE_3_SYNC_AND_WORKING_HOURS_PLAN.md` | P3-B mobile refresh is implemented; exact Android background execution remains best-effort. Working-hours collection/UI/monthly sync remain deferred. |
| `P3_A_FINDINGS_AND_REMEDIATION_LOG.md` | Its database-target and price-retention checks remain open. Its branch label and old run references need reconciliation with the current branch. |
| `PREVIEW_006_BACKLOG.md` | Historical backlog; only items explicitly carried into this document remain active. |

## 5. GitHub issue hygiene

- [#45 — Работно време](https://github.com/Per5on/spestoslav/issues/45): current, open, intentionally deferred.
- [#14 — inventory reconciliation](https://github.com/Per5on/spestoslav/issues/14): open, separate data lane; revalidate before import.
- [#1](https://github.com/Per5on/spestoslav/issues/1), [#8](https://github.com/Per5on/spestoslav/issues/8)
  and [#10](https://github.com/Per5on/spestoslav/issues/10) are old Preview 005/007-era
  specifications. They should be audited against current code before closure or reuse;
  they are not the current remediation checklist.

## 6. Next owner/engineering action

Engineering owns the next action: investigate the fuel browser test's hard-coded price expectation and make its fixture derive the expected quote from the local API response. The receipt workflow is now green. Then replace automated source collectors with a manual paste/import flow, restore fuel coverage using manually supplied source observations, and keep publication integrity checks blocking. Prepare the preview API migration for explicit approval; do not deploy or import into production as part of this work.
