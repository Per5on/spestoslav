# Neon preview data transfer

This workflow copies application data from the P-3a preview database to the fresh P-3b database. It is manual-only (workflow_dispatch) and defaults to a read-only preflight.

## Required repository secrets

Configure these in Settings → Secrets and variables → Actions → Repository secrets:

- SOURCE_DATABASE_URL: connection URI for project bg-prices-preview, branch br-soft-dust-bae0ndfr, database bgprices.
- DESTINATION_DATABASE_URL: connection URI for project spestoslav-fresh, branch br-rapid-frost-bgail1k8, database bgprices.

Rotate any database password previously pasted into chat before creating these secrets. Do not put credentials in this repository, workflow inputs, issues, or pull-request comments.

## Running

1. Run Actions → Neon preview data transfer → Run workflow on branch ops/neon-preview-data-transfer with mode preflight.
2. Inspect the log. It prints database names/roles, table row counts, exclusions, and whether read-only checks passed. It never prints connection URIs.
3. Only after a successful preflight and explicit approval, run the workflow again with mode import and confirmation exactly:
   IMPORT 44177 ROWS INTO spestoslav-fresh

The importer rechecks identities, source total, destination emptiness, table compatibility, and FK order. It copies allowlisted tables in one destination transaction; any error rolls the transaction back. It verifies row counts and resets serial/identity sequences before commit.

## Data handling

- Copies 29 application tables (expected 44,177 rows).
- Excludes source-only flyway_schema_history and playing_with_neon, and does not touch destination alembic_version.
- Preserves legacy timestamps in legacy_price_timestamp where migration changed timestamp meaning.
- Leaves unknown collection/observation timestamps NULL instead of letting destination DEFAULT now() invent historical values.
- price_observations.created_at is destination-generated at import time because the source did not contain that field.
- price_cache is expected to be empty; the importer aborts if it is not.

The script is intentionally not triggered by pushes, pull requests, schedules, or deployment events.
