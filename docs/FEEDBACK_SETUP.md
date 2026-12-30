# Private feedback delivery

Build 27 exposes the existing feedback form directly as **Обратна връзка** in the three-dot menu; the About-screen entry remains available. The menu change does not enable provider delivery by itself. The API remains unavailable until the required server-side variables are configured and a controlled live receipt test passes.

**Recommendation: keep Brevo transactional email over HTTPS as the selected provider.** It is already implemented in the backend, uses one HTTPS API call (no SMTP port dependency), supports a fixed recipient and Reply-To, and requires no new paid hosting. Do not switch providers unless Brevo account activation or sender verification blocks delivery.

Selected route: Brevo transactional email over HTTPS. Official API: https://developers.brevo.com/reference/sendtransacemail (POST https://api.brevo.com/v3/smtp/email,201with messageId). Free tier is listed at https://www.brevo.com/pricing/; provider limits/account activation still apply. No paid hosting change is needed. Yahoo SMTP465/587 cannot work on Render Free (https://render.com/docs/free.md); its optional adapter remains for a separately approved SMTP-capable environment.

Owner confirmed on 30 December 2026 that the Brevo API key was created and the sender address is verified. The owner privately saved the production Render variables on `spestoslav-api`: `FEEDBACK_PROVIDER`, `FEEDBACK_BREVO_API_KEY`, `FEEDBACK_FROM`, `FEEDBACK_RECIPIENT`, and `FEEDBACK_DELIVERY_ENABLED`. Variable names were verified through Render; secret values are not readable through the audit. The owner separately confirmed the configured values in the Render dashboard. Do not paste an API key, Yahoo app password or other credentials in chat, source, CI logs or APK configuration. `FEEDBACK_FROM` is the verified sender; the user-entered contact email is Reply-To, never From. The fixed server-side recipient is `ivyovchev@gmail.com` via `FEEDBACK_RECIPIENT`; request bodies cannot override it. Name/optional phone/email/message are sent only to the configured provider over verified HTTPS, as plain text, with no CAPTCHA or attachments. No feedback body/key is logged or saved in a public cache.

Configuration: `FEEDBACK_PROVIDER=brevo`; `FEEDBACK_DELIVERY_ENABLED=false` until account/sender/key are ready for a controlled test. Required settings: `FEEDBACK_BREVO_API_KEY`, `FEEDBACK_FROM`, and `FEEDBACK_RECIPIENT`. Enable delivery only after confirming configuration, then verify one explicit synthetic support message with the recipient.201/messageId establishes provider acceptance, not inbox delivery. Failure, malformed acknowledgement, timeout or missing credentials never returns a success claim; UI shows unavailable/generic failure and does not automatically replay writes. Per-preview quota remains5attempts/10minutes.

Production Render accepted the environment update and the latest `spestoslav-api` deployment reached `live` on 30 December 2026. `FEEDBACK_DELIVERY_ENABLED` remains `false`; no live feedback email has been sent in this configuration step. The remaining gate is an explicitly approved controlled synthetic submission to the fixed recipient, followed by verification of actual inbox receipt. HTTP 201/messageId alone proves provider acceptance, not inbox delivery. Before Google Play testing, finalize processor/retention/operator details in the Terms/Privacy draft and retain actual delivery evidence. Never describe feedback delivery as operational before the inbox test passes.

## Pre-alpha integration result — 18 November 2026

The app form submitted one synthetic message through the actual feedback API to a local SMTP receiver. The receiver verified authenticated STARTTLS, fixed recipient, supplied Reply-To and matching message body. The API returned 202 and the app displayed the acceptance message. The local receiver did not forward mail. The live availability endpoint still returns false. Use the existing Brevo HTTPS configuration with a verified sender and private Render key for the live inbox test.

For each submission the user-entered address supplies Reply-To and the Brevo-verified address supplies From. All messages go to ivyovchev@gmail.com. A two-user regression confirms the recipient stays fixed while Reply-To changes.

## Follow-up verification — 28 November 2026

The public availability endpoint returned HTTP 200 with `{"available":false}` at 18:16 Sofia time. All 13 feedback API tests passed, including the simulated Brevo acceptance and rejection paths. A separate API request returned HTTP 202 after an authenticated STARTTLS transfer to a loopback inbox. The receiver verified the fixed recipient, Reply-To and Bulgarian body with the phone omitted. Live sender configuration and final inbox delivery remain unverified. [Production availability](https://spestoslav-api.onrender.com/api/v1/feedback/availability)


## 30 December 2026 — Brevo production configuration prepared

- Owner confirmed the Brevo API key was created and the sender address verified, then privately saved the required variables on the production Render service `spestoslav-api` and confirmed their values in the dashboard.
- Render exposed the four required variable names (`FEEDBACK_PROVIDER`, `FEEDBACK_BREVO_API_KEY`, `FEEDBACK_FROM`, `FEEDBACK_DELIVERY_ENABLED`); secret values were not read. The environment update triggered a deployment that reached `live`.
- Delivery remains disabled (`FEEDBACK_DELIVERY_ENABLED=false`). No live feedback message was sent. A controlled synthetic inbox test remains pending explicit owner approval and actual receipt verification.


## 30 December 2026 — fixed recipient updated

- Owner confirmed that `ivyovchev@gmail.com` is the verified Brevo address and the intended fixed feedback recipient.
- Updated `FEEDBACK_RECIPIENT` on production Render service `spestoslav-api` to `ivyovchev@gmail.com`; Render triggered deployment `dep-dcqfjnnb9u1s73ckf1q0` from the service's configured `main` branch. At the time of this note it was still building.
- Updated the Build 27 implementation default recipient to the same address. Delivery remains disabled (`FEEDBACK_DELIVERY_ENABLED=false`); no email was sent by this configuration change. After deployment is live, run one explicitly approved synthetic submission and verify receipt in the target inbox. Provider acceptance alone is not delivery proof.


## 30 December 2026 — Owner deferral of live inbox test

The owner has explicitly moved the single synthetic live Brevo inbox test to a later stage. Status: **DEFERRED — NOT SENT, NOT VERIFIED**. Keep production `FEEDBACK_DELIVERY_ENABLED=false`. The configured recipient remains `ivyovchev@gmail.com`. Do not enable delivery or send a test until the later-stage task is resumed and the controlled test can be submitted and actual inbox receipt checked. Provider configuration and UI/API test coverage do not constitute live delivery verification. This deferred email test is separate from the current Build 27 code/CI review.


## Build 27 regression corrections — 2026-12-30

- Updated the three backend fixed-recipient assertions and the `preview007` synthetic browser assertion to the owner-confirmed recipient `ivyovchev@gmail.com`. This is a mock/synthetic test only; no live email was sent.
- Corrected `backend/tests/scenario_api.py`: synthetic grocery products (milk, oil, bread and rice) now receive explicit `LOCAL_SIMULATION` `GroceryIdentity` rows with their test group and source metadata, so they participate in the same catalogue identity join as other grocery products. This does not alter production catalogue data.
- Exact code revision tested: `49b3cea4f0bd9437b244ffaf7e69d52e8f77ef6c` on `build27/implementation`.
- Backend CI run `52758178263`: SQLAlchemy 2.0 — 235 passed, 1 skipped, 1 warning; SQLAlchemy 2.1 — 235 passed, 1 skipped, 1 warning. Compile, Ruff and inventory validation passed in both matrix jobs.
- Mobile CI run `52758178330`: strict TypeScript, npm tests, Expo dependency validation and Android JavaScript bundle passed. Full browser regression was still running when this note was written; its outcome is not yet verified.
- Fuel API source trace: `GET /api/v1/fuel-snapshot?locality_id=...` composes the locality's fuel products, branches, current prices and national offers in one response. The browser test requires the live fixture response to contain the expected product/price. Runtime response diagnosis remains pending until the browser run completes; no fuel application logic or timeout was changed.
- The synthetic live Brevo inbox receipt test remains deferred by owner instruction. `FEEDBACK_DELIVERY_ENABLED=false`; no real message was sent.
- No production database writes, production deployment, PR merge, APK build or price publication occurred.
