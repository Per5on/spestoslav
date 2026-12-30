# Neon database rename — pre-change configuration backup

Snapshot date: 2026-12-16 (UTC)
Repository/working branch: `Per5on/spestoslav` / `preview/024-alpha5`
Purpose: preserve the observed configuration before any proposed rename of Neon database `bgprices` to `spestoslav`.

> This is a configuration inventory, not a database dump or point-in-time data backup. No passwords, tokens, full connection strings, or secret values are recorded here. Values that the connected integrations do not expose are explicitly marked unknown.

## 1. Neon project and branch

- Project name: `bg-prices-preview`
- Project ID: `long-resonance-77491878`
- Region: `aws-eu-central-1` (Frankfurt)
- PostgreSQL version: 16 (database reported server version 16.16)
- Default branch: `preview`
- Branch ID: `br-snowy-morning-baym8iw6`
- Branch state at inspection: ready; default branch; not protected.
- Other branches returned by Neon were archived validation/recovery branches. The rename target is the default `preview` branch only; branch-specific database names on archived branches are not assumed to change with it.
- Project IP allow-list: empty (no IP entries configured).
- Project public connections: not blocked.
- Project logical replication: disabled.

## 2. Databases on the target branch

| Database | Neon database ID | Owner | Observed size | Intended action |
|---|---:|---|---:|---|
| `bgprices` | 454534 | `bgprices_owner` | 22 MB | Proposed rename to `spestoslav`; NOT performed |
| `spestovnik_thumbnails` | 553768 | `bgprices_owner` | Not measured | Leave unchanged |

The PostgreSQL role inventory (excluding built-in `pg_*` roles) at inspection:

- `bgprices_owner`: login, can create databases and roles.
- `spestovnik_price_publisher`: login; no create-database or create-role privilege.
- `neon_auth`: login; no create-database or create-role privilege.
- `cloud_admin`: privileged Neon-managed role.
- `neon_service`: Neon service role.
- `neon_superuser`: Neon-managed role, no login.
- `token_roles`: no login.

A read-only `pg_stat_activity` snapshot showed two sessions associated with `bgprices`: one `bgprices_owner` session and one `neon_auth` session, both through `pgbouncer` (one active and one idle at the time). This is direct evidence that the Neon Auth integration is currently using the target database.

The branch compute observed:
- Compute ID: `ep-cool-waterfall-bavczo6c`
- Direct host: `ep-cool-waterfall-bavczo6c.c-8.eu-central-1.aws.neon.tech`
- Pooled host: `ep-cool-waterfall-bavczo6c-pooler.c-8.eu-central-1.aws.neon.tech`
- Pooler enabled: false.
- Passwordless access: true.
- Compute was idle/suspended during part of the inspection; no compute settings were changed.

## 3. Neon Auth linkage — critical dependency

Neon reports a Managed Better Auth integration on branch `preview`:

- Auth provider: `better_auth`
- Auth integration database field (`db_name`): `bgprices`
- Auth base URL: `https://ep-cool-waterfall-bavczo6c.neonauth.c-8.eu-central-1.aws.neon.tech/bgprices/auth`
- JWKS URL: `https://ep-cool-waterfall-bavczo6c.neonauth.c-8.eu-central-1.aws.neon.tech/bgprices/auth/.well-known/jwks.json`
- Auth integration project ID: `3ee823fa-8fce-4743-b8ab-49c78c9cd591`

The application code reads `NEON_AUTH_BASE_URL` and `NEON_AUTH_JWKS_URL`; sign-in, session and token verification use those configured endpoints. The deployed Render API service has both variables present (values are not visible through the read-only Render variable-name endpoint).

A read-only table inventory also confirmed that the `neon_auth` schema is present in `bgprices`, with `account`, `invitation`, `jwks`, `member`, `organization`, `project_config`, `session`, `user` and `verification` tables. This confirms that authentication records are physically stored in the database being considered for rename. No row contents were read or changed.

The Neon Auth metadata read succeeded, but a full `get_neon_auth_config` read failed with an authentication error. The available Neon management operations expose changing the Auth application display name, but no operation to change the Auth integration's `db_name`. The current Auth integration's behaviour after renaming its backing database is therefore **not verified**.

**Rename gate:** do not rename while this integration still reports `db_name=bgprices` and its URLs still contain `/bgprices/auth`, unless Neon documents and confirms that the database rename automatically updates the Managed Better Auth integration and its endpoints, or a supported migration/rebinding plan is established and tested.

Neon Auth configuration reference: https://neon.com/docs/auth/guides/manage-auth-api

## 4. Render service linkage

Render workspace: `My Workspace` (workspace ID `tea-dbqur9jrjlhs73cga8eg`).

### Main Spестовник API service

- Service: `spestoslav-api`
- Service ID: `srv-dbs313ei0phs73bvvd00`
- Type: web service; Python runtime; Frankfurt; Free plan.
- Repository: `https://github.com/Per5on/spestoslav`
- Deployed branch: `main` (not `preview/024-alpha5`).
- Build command: `pip install -r backend/requirements.txt`
- Start command: `cd backend && uvicorn app.main:app --host 0.0.0.0 --port $PORT`
- Public service URL: `https://spestoslav-api.onrender.com`
- Auto-deploy: enabled on commits.
- Environment variable names observed (values are hidden): `DATABASE_URL`, `NEON_AUTH_BASE_URL`, `NEON_AUTH_JWKS_URL`, plus application/service/storage settings.
- The current `DATABASE_URL` value was not exposed or copied. It must be checked in Render before any rename.
- The current Auth URL values were not exposed or copied. Their presence is confirmed; their exact configured values must be compared privately with the Neon Auth URLs above before any rename.

### Separate preview API service

- Service: `bg-prices-preview-api`
- Service ID: `srv-dbquvjmi0phs738lrnq0`
- Repository: `https://github.com/Per5on/testing`
- Deployed branch: `preview/2026-11`
- Public service URL: `https://bg-prices-preview-api.onrender.com`
- Runtime: Docker; Frankfurt; Free plan.
- Environment variable names include `DB_URL`, `DB_USER`, `DB_PASSWORD`, and pool/Flyway settings. Their values are hidden and their target database is not established by this inspection.
- This is a separate service/repository from the main `spestoslav-api`; do not change it unless its actual database target is proven to be the rename target.

Render's read-only variable listing omits values inherited from linked environment groups. Those group-level variables were not inventoried.

## 5. GitHub Actions and repository connection consumers

Repository: `Per5on/spestoslav`; inspected source ref: `preview/024-alpha5`.

### `.github/workflows/refresh-price-publication.yml`

- Schedule: every four hours at minute 37 (`37 */4 * * *`).
- Job runs only when `github.ref == refs/heads/main`.
- Reads protected secret `PRICE_PUBLISH_DATABASE_URL`.
- Publishes through `scripts/refresh_live_prices.py` and verifies the public API at `https://spestoslav-api.onrender.com`.
- Also reads `FUELO_API_KEY`; this is not a database connection.
- Secret values are not readable through the connected GitHub integration.

### `.github/workflows/daily-category-prices.yml`

- Schedule: 06:00 Europe/Sofia daily.
- Job runs only on `main`.
- Reads protected secret `CATEGORY_PRICE_DATABASE_URL` as `DATABASE_URL`.
- Loads category prices using `scripts/load_kolkostruva_prices.py`.
- Verifies public prices through `https://spestoslav-api.onrender.com`.
- The secret's actual target host, branch, database and role are unknown until its value is checked privately.

### `.github/workflows/daily-price-checks.yml`

- Scheduled source checks do not connect directly to PostgreSQL.
- Optional manual publication-config check reads `PRICE_PUBLISH_DATABASE_URL` and verifies it read-only.
- No secret values were exposed.

### `.github/workflows/backend-workers.yml`

- Scheduled receipt/Fuelo workers call the public API; no direct Neon database URL is declared in this workflow.
- Reads `COLLECTOR_API_KEY` and `FUELO_API_KEY` for service authentication/source access, not as database URLs.

The GitHub integration used for this inspection does not support reading the repository/organization Actions secrets API. Secret names above come from workflow source; whether the two database secrets point to `bgprices` cannot be independently confirmed from the connector.

## 6. Repository/local development configuration

- `backend/.env.example` sets local development `DATABASE_URL` to `postgresql://postgres:password@localhost:5432/spestoslav`.
- `backend/app/db.py` reads `DATABASE_URL` from the environment and normalizes the PostgreSQL driver; it does not hardcode a remote Neon database name.
- `backend/app/auth.py` reads `NEON_AUTH_BASE_URL` and `NEON_AUTH_JWKS_URL` from the environment.
- `backend/app/mobile_auth.py` sends authentication requests to the configured Auth base URL.
- The example's local database name `spestoslav` is a development convention; it is not proof that all hosted services currently target the Neon database `bgprices`.

## 7. Communication and linkage map

Observed data/application path:

1. Main Render service `spestoslav-api` serves the public API and has a `DATABASE_URL` variable configured.
2. GitHub Actions publication workflow connects using `PRICE_PUBLISH_DATABASE_URL` and verifies the published API through `spestoslav-api.onrender.com`.
3. Daily category import connects using `CATEGORY_PRICE_DATABASE_URL` and checks the same public API.
4. The main API's sign-in/session flow calls Managed Neon Auth through `NEON_AUTH_BASE_URL`; JWT verification uses `NEON_AUTH_JWKS_URL`.
5. Managed Neon Auth metadata currently identifies `bgprices` as its backing database.
6. A separate Render preview service has a `DB_URL` setting but belongs to another repository and has not been linked to the target database by evidence.

## 8. Required pre-rename checks and cutover sequence

Do not perform the rename until all items below are resolved:

- [ ] Privately inspect Render `spestoslav-api` `DATABASE_URL`; confirm it targets project `long-resonance-77491878`, branch `br-snowy-morning-baym8iw6`, database `bgprices`, and record role/connection mode without disclosing the password.
- [ ] Privately inspect Render `NEON_AUTH_BASE_URL` and `NEON_AUTH_JWKS_URL`; confirm whether they match the Auth URLs recorded above.
- [ ] Privately inspect GitHub Actions `PRICE_PUBLISH_DATABASE_URL` and `CATEGORY_PRICE_DATABASE_URL`; confirm which target each points to and record the role/connection mode without exposing credentials.
- [ ] Resolve the Managed Better Auth dependency. Obtain authoritative confirmation or a supported plan to keep the Auth integration, endpoint URLs, JWKS and existing users/sessions working after the database rename.
- [ ] Check for any additional secret stores, local `.env` files, external collectors or third-party integrations not visible to the connected read-only tools.
- [ ] Confirm `spestoslav` does not already exist on the target branch immediately before rename.
- [ ] Capture a real data backup/export or an agreed Neon restore point if required by the owner; this document is not a data backup.
- [ ] Plan to update every confirmed consumer's database path and Auth endpoint values, then restart/redeploy only the affected services/workflows as separately approved.
- [ ] After cutover, verify PostgreSQL connections, API readiness/data reads, publication read-only connectivity and a real Auth sign-in/JWKS flow before declaring success.

## 9. Change status

- Database rename: **NOT PERFORMED**.
- Database data/schema/roles/grants: not intentionally changed.
- Render settings/secrets: not changed.
- GitHub secrets/variables: not changed.
- Neon Auth settings: not changed.
- Product source code: not changed.
- This note records observed configuration and unresolved dependencies as of the snapshot time. Re-read live state immediately before any later change.
