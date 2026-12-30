# Спестовник

Android price-comparison app for Bulgaria, built with Expo/React Native + TypeScript, FastAPI, Neon PostgreSQL and Render. Bulgarian is the default language.

**Continue the ongoing project:** [Fresh project guide, delivery process and handoff](docs/FRESH.md) is the primary continuation reference for the active `spestoslav-fresh` branch. The separate [CHANGELOG](CHANGELOG.md) records changes by build. Detailed evidence and decisions remain in [project activity](docs/ACTIVITY_LOG.md) and [project communication](docs/PROJECT_COMMUNICATION.md). Historical Alpha.6 remediation and preview records are preserved for reference; follow Fresh for current branch/build instructions.

## Local development

API:

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
uvicorn app.main:app --reload
```

Android:

```bash
cd mobile
npm ci
npm run typecheck
npm test
npx expo start
```

Use `npm ci` normally, including its reviewed dependency-patch postinstall hook. Patches preserve SDK 54 compatibility with fixed image parsing and protect config merging; they fail visibly if the locked dependency source changes. See [audit notes](docs/AUDIT_2026-11-15.md).

## Verification

```bash
cd backend
PYTHONPATH=. pytest -q
cd ..
python scripts/validate_inventory.py
```

Set `TEST_DATABASE_URL` to a disposable PostgreSQL database to include migration, concurrency and transaction checks. CI runs PostgreSQL 16 with SQLAlchemy 2.0 and 2.1. Never point test setup at the shared preview database.

This is a preview app. Branch inventory and real price coverage remain incomplete. Demo photos are explicitly separate and have no asserted price. Camera scanning, sign-in and private receipt workflows must be distinguished from live-account/physical-device acceptance. No server credentials belong in the app.

Release notes: [CHANGELOG](CHANGELOG.md). Current candidate metadata: [mobile/preview.json](mobile/preview.json).
