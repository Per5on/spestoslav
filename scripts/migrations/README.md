# Shared-preview SQL history

The active preview still has Flyway-origin schema history. Do not replay an independent Alembic baseline or an old bootstrap script over it.

- `legacy_preview_marketplace.sql`: historical non-idempotent 0003-equivalent bootstrap, retained for provenance/recovery. Not a current import/deploy instruction.
- `preview_backend_workflows.sql`: earlier additive compatibility/workflow preparation, already applied to shared preview. Do not use it to recreate retired postal storage.
- Later explicit SQL lives in `backend/migrations/sql/`: 0006 Home/postal retirement is already applied; 0007 grocery/receipt additions are tested in isolation and await rollout authorization.

Current path/state: `docs/decisions/migration-strategy.md` and `docs/PROJECT_STATUS.md`.

## Imported fresh destination database

The imported `spestoslav-fresh` destination reports `alembic_version.version_num = 0015_fresh_schema_contract`, while the repository's current Alembic graph ends at 0010. The transfer workflow intentionally does not alter `alembic_version`. Do **not** run `alembic upgrade` against that destination until the schema contract/history is reconciled.

For the feedback inbox, `scripts/migrations/feedback_inbox.sql` is a forward-only, idempotent SQL patch intended for that destination after explicit owner approval and a verified backup. It does not update the unknown Alembic marker. `backend/migrations/versions/0011_feedback_submissions.py` remains the normal migration for fresh isolated development/test databases whose Alembic history is 0010. Neither path has been applied to production.
