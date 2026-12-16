# Neon database topology and connection map

**Status:** verified inventory snapshot, 2026-12-16. **Names remain unchanged.**
**Repository:** `Per5on/spestoslav`, branch `preview/024-alpha5`.

This file is the canonical naming and linkage reference for future developers and Codex sessions. Read it before changing a database name, connection string, Auth endpoint, or database consumer. It describes the observed Neon `preview` branch only; it is not a claim that every deployed environment uses that branch.

## 1. Names — do not conflate these resources

| Layer | Exact current name / identifier | Meaning |
|---|---|---|
| GitHub repository | `Per5on/spestoslav` | Source repository; not a database |
| Neon project | `bg-prices-preview` | Neon project name; not a database name |
| Neon project ID | `long-resonance-77491878` | Stable project identifier |
| Neon branch | `preview` | Default branch inspected |
| Neon branch ID | `br-snowy-morning-baym8iw6` | Branch identifier |
| Price database on this branch | `bgprices` | Main price/application database |
| Thumbnail database on this branch | `spestovnik_thumbnails` | Separate thumbnail-related database; do not assume it is part of the price DB |
| Main Render API | `spestoslav-api` | Render web service, not a database |
| Main Render API URL | `https://spestoslav-api.onrender.com` | Public API endpoint |
| Managed Neon Auth database field | `bgprices` | Auth integration currently identifies the price DB |
| Local example DB name | `spestoslav` | Localhost-only value in `backend/.env.example`; not evidence of a hosted DB |

**Important negative fact:** On the inspected Neon `preview` branch, the database list contained `bgprices` and `spestovnik_thumbnails`; it did **not** contain a database named `spestoslav`. Do not describe `spestoslav` as the current hosted price database.

## 2. Neon branch inventory

Project `bg-prices-preview` (`long-resonance-77491878`), region `aws-eu-central-1` (Frankfurt), PostgreSQL 16.16. Default branch `preview` (`br-snowy-morning-baym8iw6`).

| Database name | Neon database ID | Owner | Role in this project |
|---|---:|---|---|
| `bgprices` | 454534 | `bgprices_owner` | Main price/application database; Managed Better Auth schema is also present here |
| `spestovnik_thumbnails` | 553768 | `bgprices_owner` | Separate thumbnail database; leave untouched unless its own dependency map authorizes work |

Database names are branch-scoped. Do not assume the same names or IDs on archived, recovery, validation, production, or other branches. Re-list databases on the exact project and branch before any operation.

## 3. Connection and service linkage

The observed intended/declared relationship is:

```text
GitHub repository: Per5on/spestoslav
  ├─ Render service: spestoslav-api (deployed from main, not preview/024-alpha5)
  │    ├─ DATABASE_URL ───────────────> target not independently verified
  │    ├─ NEON_AUTH_BASE_URL ─────────> Managed Neon Auth endpoint (value hidden in Render)
  │    └─ NEON_AUTH_JWKS_URL ─────────> Managed Neon Auth JWKS (value hidden in Render)
  │
  ├─ GitHub Actions: refresh-price-publication.yml
  │    └─ PRICE_PUBLISH_DATABASE_URL -> target not independently verified
  │
  └─ GitHub Actions: daily-category-prices.yml
       └─ CATEGORY_PRICE_DATABASE_URL -> target not independently verified

Neon project bg-prices-preview / branch preview
  ├─ database bgprices
  │    └─ schema neon_auth (Managed Better Auth tables are present)
  └─ database spestovnik_thumbnails
       └─ separate database; no linkage to the main API established here

Local backend/.env.example
  └─ DATABASE_URL -> localhost:5432/spestoslav (example only; not hosted linkage)
```

### Confirmed code/config relationships

- Backend database access reads `DATABASE_URL`; `backend/app/db.py` does not hardcode a hosted Neon database name.
- Backend authentication reads `NEON_AUTH_BASE_URL` and `NEON_AUTH_JWKS_URL`; `backend/app/mobile_auth.py` uses the configured Auth base URL.
- Render service `spestoslav-api` has the variable names `DATABASE_URL`, `NEON_AUTH_BASE_URL`, and `NEON_AUTH_JWKS_URL`. The connected read-only listing does not expose values.
- `refresh-price-publication.yml` reads GitHub Actions secret `PRICE_PUBLISH_DATABASE_URL`.
- `daily-category-prices.yml` reads `CATEGORY_PRICE_DATABASE_URL` and passes it as `DATABASE_URL`.
- The GitHub integration used for this inventory cannot read Actions secret values. Never infer their target from the secret names.
- Render's environment-variable listing hides values and may omit linked environment-group values. Never infer a target from a variable name alone.
- The separate Render service `bg-prices-preview-api` belongs to repository `Per5on/testing`; its `DB_URL` target was not established. Do not include it in this project's dependency graph without evidence.

## 4. Managed Neon Auth — critical dependency

On Neon project `bg-prices-preview`, branch `preview`, the Managed Better Auth metadata reported:

- provider: `better_auth`
- `db_name`: `bgprices`
- Auth base URL: `https://ep-cool-waterfall-bavczo6c.neonauth.c-8.eu-central-1.aws.neon.tech/bgprices/auth`
- JWKS URL: `https://ep-cool-waterfall-bavczo6c.neonauth.c-8.eu-central-1.aws.neon.tech/bgprices/auth/.well-known/jwks.json`
- Auth integration project ID: `3ee823fa-8fce-4743-b8ab-49c78c9cd591`

The `neon_auth` schema was observed inside `bgprices`, with tables `account`, `invitation`, `jwks`, `member`, `organization`, `project_config`, `session`, `user`, and `verification`. Thus Auth data is physically associated with `bgprices` in this branch.

The full Auth config read failed with an authentication error. The available management operations did not expose a supported way to change the integration's `db_name`. Behaviour of this Auth integration after a database rename is **unknown and unverified**.

**Do not rename `bgprices` or change Auth endpoints until Neon confirms supported Auth behaviour or a supported migration/rebinding plan has been tested.** Preserve existing user/session data and verify sign-in and JWKS after any separately approved cutover.

## 5. Follow-up read-only verification — Auth and thumbnail database

A subsequent read-only check on 2026-12-16 successfully retrieved the full Managed Neon Auth configuration (the earlier backup note records the first failed attempt; this later read supersedes that limitation for the current snapshot):

- Auth integration still reports `db_name=bgprices` on branch `preview`.
- Base URL and JWKS URL are exactly the endpoints listed in section 4.
- Trusted origin includes `https://spestoslav-api.onrender.com`, matching the main Render API's public URL.
- Email/password sign-up is enabled; email verification is not required by the current configuration.
- Google OAuth is listed as a shared provider; client credentials are not exposed.
- Neon Auth's shared email provider is configured as `auth@mail.myneon.app` / `Neon Auth`.
- Organization plugin is enabled; magic-link and phone-number plugins are disabled.
- Auth webhook and log export are disabled.

This confirms Neon-side Auth metadata is internally consistent with the named main API origin. It does **not** prove that Render's hidden `NEON_AUTH_BASE_URL` and `NEON_AUTH_JWKS_URL` values exactly match, nor does it prove a successful live sign-in. No Auth settings were changed.

The separate `spestovnik_thumbnails` database contains two public tables:
- `catalogue_thumbnails(code, sha256, data)`, with a composite primary key `(code, sha256)`, SHA-256 format and payload-size checks.
- `symbolic_thumbnails(code, width, height, data, sha256, source_url, license)`, keyed by `code`, with dimension/payload/hash checks and a constraint requiring `license='MIT'`.

This establishes that the thumbnail database stores binary thumbnail payloads and metadata. It does not by itself identify every runtime or ingestion consumer; code/connection references must still be traced before treating this DB as unused or changing it.

## 5. Connection-string status and remaining checks

The actual values (including hosts/database paths) of these connections were not exposed during the read-only inspection:

| Consumer | Variable / secret | Current target status |
|---|---|---|
| Render `spestoslav-api` | `DATABASE_URL` | Unknown; verify privately |
| Render `spestoslav-api` | `NEON_AUTH_BASE_URL` | Variable exists; compare privately to endpoint above |
| Render `spestoslav-api` | `NEON_AUTH_JWKS_URL` | Variable exists; compare privately to JWKS above |
| GitHub Actions publication workflow | `PRICE_PUBLISH_DATABASE_URL` | Secret referenced; value/target unknown |
| GitHub Actions category workflow | `CATEGORY_PRICE_DATABASE_URL` | Secret referenced; value/target unknown |
| Local example | `DATABASE_URL` | Known localhost example only |
| Separate Render preview service | `DB_URL` | Different repository/service; target unknown |

When privately checking a connection string, record only the non-secret components needed for traceability: Neon project/host, branch/endpoint, database name, role, and direct-vs-pooled mode. **Never copy passwords, tokens, or complete secret-bearing URLs into repository documentation, issues, logs, or chat.** Do not ask the owner to paste secrets into chat.

## 6. Naming rules for future work

1. Always identify a database by the tuple **Neon project ID + branch ID/name + database name**. A bare name is insufficient.
2. Use `bgprices` when referring to the observed main price DB on project `long-resonance-77491878`, branch `br-snowy-morning-baym8iw6` (`preview`).
3. Use `spestovnik_thumbnails` only for the separate thumbnail DB. Do not silently merge it with, rename it alongside, or substitute it for `bgprices`.
4. Treat `spestoslav` in `backend/.env.example` as a localhost sample only unless live evidence proves otherwise.
5. Distinguish GitHub repository `Per5on/spestoslav`, Neon project `bg-prices-preview`, Render service `spestoslav-api`, and database `bgprices`. Similar names do not imply shared identity.
6. Before editing any connection, inspect the exact consumer and verify its current target. Update all confirmed consumers only under a separately approved change plan.
7. Do not rename resources, rotate credentials, alter Auth configuration, or deploy as part of a documentation update.

## 7. Current state and obstacles

- All Neon database names remain unchanged; no rename was performed.
- No connection strings, secrets, Auth settings, Render settings, or GitHub Actions settings were changed.
- No product code or database contents were changed by this documentation task.
- **Open obstacle 1:** Neon Auth is bound to `bgprices`; post-rename endpoint and integration behaviour is not verified.
- **Open obstacle 2:** Render DB/Auth variable values are hidden from the connected read-only integration.
- **Open obstacle 3:** GitHub Actions DB secret values cannot be read through the connected GitHub integration.
- **Open obstacle 4:** The separate thumbnail database's consumers were not exhaustively mapped in this inventory.
- **Open obstacle 5:** The main Render API deploys from `main`, whereas this work is on `preview/024-alpha5`; do not assume preview branch changes are live.

For the historical pre-rename snapshot and detailed checks, see [NEON_DATABASE_RENAME_BACKUP_2026-12-16.md](NEON_DATABASE_RENAME_BACKUP_2026-12-16.md). That backup note is a configuration inventory, not a database dump or restore point.
