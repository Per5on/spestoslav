# Next Android build — release checklist (28 December 2026)

## Owner-approved scope

The owner approved work on steps 1–5 below. Preserve current working functionality and keep changes additive. Do not merge to `main`, deploy production services, enable feedback email delivery, or package/release an APK under this approval.

Feedback email delivery remains disabled. Brevo activation is a separate later decision; do not request or configure credentials as part of this work.

## Release sequence

1. **Freeze and verify the baseline**
   - Identify the exact source commit and inspect open PRs, CI and deployment compatibility.
   - Reconcile the candidate app source with newer production/backend changes without losing existing features.
   - Keep all work on a dedicated feature branch.
2. **Finish the fuel selector**
   - Keep the existing four tabs and navigation unchanged.
   - Seven options in two rows: row 1 `Бензин 95 · Бензин 98+ · Метан`; row 2 `Дизел · Дизел+ · Автогаз · EV`.
   - Equal distribution within each row, compact button height and inset spacing matching the other tabs.
   - Keep price filtering honest: do not create or imply Methane/EV prices without verified product and observation data.
3. **Complete the interface review**
   - Review all four tabs, locality selection, catalogue, filters, price states, account, recovery, feedback, loading/offline/error states and six languages.
   - Check small and large Android layouts, text wrapping, spacing, contrast and accessibility.
   - Record defects, fix them and repeat the review. Visual acceptance on an Android device remains required before build approval.
4. **Verify account functionality**
   - Retain the existing managed identity provider and user/session model.
   - Test registration, sign-in, session restore, expiry/refresh, password recovery, sign-out and account-data isolation.
   - Verify Google OAuth configuration separately; do not claim production readiness without real provider credentials and redirect-origin checks.
5. **Make feedback safe while delivery is disabled**
   - Preserve the feedback form and its explicit unavailable state while the provider is not configured.
   - Review persistence/retry requirements without enabling email or falsely reporting successful delivery.
   - Email delivery must remain disabled until a provider is configured and delivery/retry is deliberately tested.
6. **Verify data and performance** (after steps 1–5)
   - Check locality/retailer/product correctness, price freshness and real API timings.
   - Reduce redundant requests only where measurements support it; retain useful indexes and history.
7. **Run release checks** (after steps 1–6)
   - Backend tests, mobile typecheck/lint/tests, six-language layout checks, Android build validation and regression checks.
8. **Release gate**
   - Tag the verified candidate, obtain owner approval for packaging, build/install the APK, and complete hands-on acceptance before any production release.

## Baseline and working branch

- Repository: `Per5on/spestoslav`
- Candidate source: `fix/alpha2m-fuel-grocery-scan` at `f2ae6d8ed4865d6de911fdcc8825df0e9946d4ed` (open PR #32).
- `main` at baseline inspection: `532c6f5d1c260d79d51c4d43299076ba16d0b205`.
- Candidate and `main` have diverged (candidate 121 commits ahead, 10 behind). The candidate contains the current Expo app, account, receipt and feedback workflows; `main` contains newer production/data-transfer changes. Do not merge or replace either branch blindly.
- Dedicated work branch: `work/pre-build-steps-1-5-2026-12-28`, initially at the candidate commit above.
- Draft validation PR: [#48](https://github.com/Per5on/spestoslav/pull/48), targeting the candidate branch (not `main`); do not merge.
- Live Render API `spestoslav-api` is configured to auto-deploy from `main`; latest live deployment inspected was commit `8891451f998ef385cd615bb92cfb0799290c34f3` (PR #44, 12 December). Its deployed code does not include the candidate's `/api/v1/auth/request-password-reset` and `/api/v1/auth/reset-password` routes.
- Render environment variable names include `NEON_AUTH_BASE_URL`, `NEON_AUTH_JWKS_URL`, and feedback settings; values are not exposed by the service audit. No `FEEDBACK_BREVO_API_KEY` or `FEEDBACK_SMTP_PASSWORD` key is configured.
- The source preview branch `spestoslav-alpha-preview` has Neon Auth enabled; destination branch `spestoslav-fresh` has Neon Auth disabled. Render has `NEON_AUTH_BASE_URL` and `NEON_AUTH_JWKS_URL` environment-variable names, but the connector does not expose their values, so the live service's exact provider branch is not confirmed. The inspected source provider exposes email/password and OTP verification; Google is listed with shared development credentials and no client ID/secret. The app does not currently expose Google sign-in.
- Destination data remains Neon project `late-dew-11889450`, branch `br-rapid-frost-bgail1k8`, database `bgprices`.
- Destination `alembic_version` reports `0015_fresh_schema_contract`, while the repository's Alembic graph ends at `0010`; the data-transfer workflow explicitly leaves this marker untouched. Do not run `alembic upgrade` against the destination until its history is reconciled. A separate idempotent forward-only SQL patch is recorded at `scripts/migrations/feedback_inbox.sql`; it is not applied. No production migration or deployment was performed.

## Progress

- [x] Plan recorded in repository.
- [x] Dedicated work branch created; existing branches and PR #32 left untouched.
- [x] Baseline branch, exact candidate commit, live Render deployment and relevant environment-variable names audited.
- [ ] Baseline reconciliation: candidate backend and live API differ; password-reset endpoints are missing from the deployed API. Prepare and validate the compatible backend update before any release deployment.
- [x] Fuel selector implemented on the isolated branch: seven options, two rows, compact buttons, inset panel, six-language labels, and no fabricated Methane/EV prices.
- [ ] Fuel selector focused browser tests and full mobile/backend CI (PR #48 checks currently pending).
- [ ] Full interface review and defect fixes; Android-device visual acceptance remains required.
- [ ] Account flow verification. Candidate includes email sign-in, session handling and OTP password reset; production API currently lacks the reset endpoints. Google OAuth is not production-ready and is not exposed in the app.
- [x] Feedback persistence implementation added on the isolated branch: dedicated `feedback_submissions` table, migration 0011, PENDING status, timestamps/source, pseudonymized shared rate-limit keys, and truthful app copy.
- [ ] Feedback migration/API tests and CI verification. Email delivery and any sender worker remain disabled/deferred.
- [ ] Later steps 6–8 remain pending.

## Decisions and constraints

- Existing four-tab navigation is approved and must not be rearranged.
- Fuel taxonomy currently has five priced products. Methane/CNG and EV are not to be presented as priced products until matching verified data and units exist.
- Feedback email delivery is intentionally disabled. The new inbox stores submissions as `PENDING`; POST acceptance means the database committed the message, not that an email was sent. No worker/retry schedule is enabled yet. SMTP on the current Render free service is not assumed to work. Brevo is not to be enabled without a deliberate owner decision.
- The production destination's Alembic marker is not represented in the current repository. Use only the reviewed standalone SQL patch after explicit approval and backup; never assume Alembic revision 0011 can be applied to that destination.
- No production database cleanup, destructive migration, index removal, service deployment, APK packaging or release is included in steps 1–5.
