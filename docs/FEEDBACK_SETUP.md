# Private feedback delivery

## Current implementation status — 28 December 2026

The isolated pre-build branch adds a durable private inbox. The API stores each accepted submission in `feedback_submissions` with its name, reply email, optional phone, message, source, server timestamp, `PENDING` delivery status, attempt counters and future retry fields. Rate limiting is shared across API instances using HMAC-pseudonymized email and client-source identifiers; raw source IP is not stored in this table.

Email delivery remains **disabled**. The app now says that a message was saved and that email delivery is off. HTTP 202 is returned only after the database commit; it does not claim that an email was sent. No delivery worker or automatic retry schedule is active. The inbox schema is represented by Alembic revision `0011_feedback_submissions` for fresh development/test databases. The imported production destination instead reports `alembic_version = 0015_fresh_schema_contract`, a marker not present in the repository's Alembic graph. Do not run `alembic upgrade` against that destination. Its forward-only additive patch is `scripts/migrations/feedback_inbox.sql`; it must be reviewed and applied only after explicit owner approval and a verified backup. No production migration or deployment has been performed.

The fixed recipient remains `ivo77@duck.com`. A future decision to enable email must include a configured provider, a persistent worker with bounded retries/backoff, and explicit tests of acceptance, rejection and retry behaviour. Do not enable Brevo or SMTP as part of the current pre-build work.



Selected route: Brevo transactional email over HTTPS443. Official API: https://developers.brevo.com/reference/sendtransacemail (POST https://api.brevo.com/v3/smtp/email,201with messageId). Free tier is listed at https://www.brevo.com/pricing/; provider limits/account activation still apply. No paid hosting change is needed. Yahoo SMTP465/587 cannot work on Render Free (https://render.com/docs/free.md); its optional adapter remains for a separately approved SMTP-capable environment.

Owner must create the free Brevo account, verify the sender they own, and privately configure `FEEDBACK_BREVO_API_KEY` in the API service's Render Environment. Do not paste an API key, Yahoo app password or other credentials in chat, source, CI logs or APK configuration. `FEEDBACK_FROM` is the verified sender; the user-entered contact email is Reply-To, never From. Recipient is fixed server-side to ivo77@duck.com; request bodies cannot override it. Name/optional phone/email/message are sent only to the configured provider over verified HTTPS, as plain text, with no CAPTCHA or attachments. No feedback body/key is logged or saved in a public cache.

Configuration: `FEEDBACK_PROVIDER=brevo`; `FEEDBACK_DELIVERY_ENABLED=false` until account/sender/key are ready for a controlled test. Required secrets: FEEDBACK_BREVO_API_KEY and FEEDBACK_FROM. Enable delivery only after confirming configuration, then verify one explicit synthetic support message with the recipient.201/messageId establishes provider acceptance, not inbox delivery. Failure, malformed acknowledgement, timeout or missing credentials never returns a success claim; UI shows unavailable/generic failure and does not automatically replay writes. Per-preview quota remains5attempts/10minutes.

Owner confirmed account/key setup is not yet complete. Keep unavailable state honest and continue independent readiness work. Before GooglePlay testing, finalize processor/retention/operator details in the Terms/Privacy draft and actual delivery evidence. Never describe the app as fully live before these gates pass.

## Pre-alpha integration result — 18 November 2026

The app form submitted one synthetic message through the actual feedback API to a local SMTP receiver. The receiver verified authenticated STARTTLS, fixed recipient, supplied Reply-To and matching message body. The API returned 202 and the app displayed the acceptance message. The local receiver did not forward mail. The live availability endpoint still returns false. Use the existing Brevo HTTPS configuration with a verified sender and private Render key for the live inbox test.

For each submission the user-entered address supplies Reply-To and the Brevo-verified address supplies From. All messages go to ivo77@duck.com. A two-user regression confirms the recipient stays fixed while Reply-To changes.

## Follow-up verification — 28 November 2026

The public availability endpoint returned HTTP 200 with `{"available":false}` at 18:16 Sofia time. All 13 feedback API tests passed, including the simulated Brevo acceptance and rejection paths. A separate API request returned HTTP 202 after an authenticated STARTTLS transfer to a loopback inbox. The receiver verified the fixed recipient, Reply-To and Bulgarian body with the phone omitted. Live sender configuration and final inbox delivery remain unverified. [Production availability](https://spestoslav-api.onrender.com/api/v1/feedback/availability)
