# Account and API compatibility report — 28 December 2026

## Scope and result

This is a read-only compatibility review of draft PR #48 and the currently deployed Render API. No provider settings, production secrets, database state, or deployments were changed.

**Result: not production-compatible yet.** The app candidate and backend candidate contain the account recovery flow, but the live API is behind the candidate and the live Neon Auth branch binding cannot be proven from the available configuration metadata.

## Verified facts

| Area | Finding | Status |
|---|---|---|
| Render service | `spestoslav-api` deploys the repository's `main` branch, with auto-deploy on commit. | Verified |
| Live backend revision | Latest live deploy is `8891451f998ef385cd615bb92cfb0799290c34f3` (12 Dec 2026). | Verified |
| Render auth configuration | Service has `NEON_AUTH_BASE_URL` and `NEON_AUTH_JWKS_URL` variable names. Render exposes names only; values are hidden. | Present, values unverified |
| Source preview Neon Auth | Neon Auth is enabled on preview branch `br-soft-dust-bae0ndfr`, provider Better Auth, project `3ee823fa-8fce-4743-b8ab-49c78c9cd591`. | Verified |
| Source preview OAuth | Google uses Neon's shared development credentials only. | Verified |
| Source preview redirect trust | `https://spestoslav-api.onrender.com` is listed as a trusted domain. | Verified |
| Destination Neon Auth | Neon Auth is not enabled on destination branch `br-rapid-frost-bgail1k8`. | Verified |
| Candidate backend | `backend/app/mobile_auth.py` implements sign-up, sign-in, refresh, sign-out, request-password-reset and reset-password routes under `/api/v1/auth`. | Code verified |
| Live backend recovery routes | Live deploy predates the candidate recovery-route implementation. The live revision therefore cannot serve the candidate's new reset endpoints. | Incompatible until rollout |
| App session model | Native bridge uses provider session cookie plus short-lived JWT; app stores session credentials in OS secure storage. | Candidate design |
| Google sign-in | No production-ready Google OAuth credentials are configured; shared credentials are not suitable for production. Google login is not exposed in the app. | Correctly not offered |

## Compatibility implications

1. **Password recovery is not live-ready.** The candidate mobile flow depends on `POST /api/v1/auth/request-password-reset` and `POST /api/v1/auth/reset-password`. The current live API deploy does not include these routes.
2. **Do not point the app at the destination branch's Auth service yet.** Neon Auth is disabled there. The Render variable names exist, but their values are not readable through the service metadata, so the exact provider branch currently used by production is unconfirmed.
3. **Do not switch identity providers or create another Auth project as a workaround.** Preserve the existing Better Auth identity state. First confirm the two Render URL values match the intended existing Neon Auth branch and database.
4. **Email verification behaviour must be checked against the selected branch.** The native sign-up bridge requires a provider session cookie; if the provider requires OTP verification before session creation, the app must complete that step before treating sign-up as successful.
5. **Google remains disabled for production.** It requires the owner's own OAuth client credentials and trusted app redirect origins; do not promote Neon's shared testing credentials.

## Required rollout sequence

1. Privately verify the live Render `NEON_AUTH_BASE_URL` and `NEON_AUTH_JWKS_URL` values against the intended existing Neon Auth branch. Do not paste secrets into chat or logs.
2. Confirm that branch's email/password, OTP verification/reset settings and allowed origins. Keep the existing identity database.
3. Reconcile the destination branch's disabled Neon Auth state with the intended provider binding. This is a separate approved infrastructure change, not part of this code-only review.
4. Deploy the candidate backend routes to a non-production target first, then test sign-up, sign-in, refresh, sign-out, unknown-account reset, valid OTP reset, expired/invalid OTP, rate limits and session revocation.
5. Only after those checks, approve a production backend rollout and perform a controlled account recovery test. No production migration or deployment is authorized by this report.

## Current decision

Keep PR #48 draft. Do not claim account recovery is production-ready, do not enable Google sign-in, and do not alter Neon Auth or Render environment values until the provider binding is explicitly confirmed. Feedback email delivery remains disabled and is independent of account OTP email delivery.
