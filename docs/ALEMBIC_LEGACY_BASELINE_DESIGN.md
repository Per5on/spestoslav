# Truthful Alembic baseline for the legacy preview schema

Status: dual-lineage implementation committed on p3-a-remediation; database execution and end-to-end legacy validation remain pending.
Target examined: Neon project `long-resonance-77491878`, preview branch
`br-soft-dust-bae0ndfr`, database `bgprices`.
This document describes a migration architecture, not an instruction to run it.

## 1. Do not relabel the existing preview history

The preview records Flyway baseline version 5 and successful
`V6__add_price_note.sql`; it has no Alembic revision table. The repository
chain `0001_initial`–`0014_category_price_collected_at` is a separate
fresh-install history. It is not evidence that those revisions ran on preview.

Therefore:
- Do not stamp preview at `0012`, `0014`, or head.
- Do not replay `0001`–`0010` on preview.
- Do not replay `0006`; it contains destructive data retirement.
- Use `fresh@head` for normal new installations. Use `legacy@head` only
  when deliberately upgrading an existing Flyway/V6 database. Because the
  lineages are separate, never use unqualified `alembic upgrade head`.

## 2. ORM contract corrections made on the remediation branch

The SQLAlchemy mappings have been adjusted to reflect the observed legacy
contract rather than asserting that the preview must be tightened to match
the original fresh-install DDL:

- `StoreBranch.locality_id` is nullable. The preview has 0 NULL values today,
  but that does not make the column NOT NULL; no constraint change is proposed.
- `UserSubmission` maps the actual `location_label`, `latitude` and
  `longitude` fields and retains `reviewed_at`. It no longer maps the
  absent `locality_id`. The table has 0 rows and inspected API entry points
  did not use that ORM attribute. The fresh-install-only `locality_id`
  column may remain in the database; an ORM need not map every unused column.
- `Locality` maps optional latitude/longitude coordinates.
- `StoreBranch` maps the existing denormalized retailer/location fields and
  operational timestamps in addition to normalized identity fields.
- `Product` maps its existing created/updated timestamps and the partial
  unique barcode index definition.
- `PriceObservation` maps legacy currency, created timestamp and price note,
  in addition to the post-provenance timestamp fields.
- Existing legacy indexes are represented where they are part of the active
  mapping contract; extra legacy indexes are not candidates for removal.

These are ORM mapping changes only. They do not add, remove, backfill, or
tighten any database columns or constraints. They have not yet been run
through backend CI or an ORM-vs-schema metadata comparison.

## 3. Keep two separately selectable Alembic heads — do not merge histories

A conventional Alembic merge revision is not appropriate here. A merge
revision with both the fresh-install and legacy-preview heads as parents would
require both histories to be present before the merge can run. A fresh
database and an existing Flyway-managed database each follow only one of
those histories. Merging them would either fail or encourage a false stamp.

Keep two explicitly labelled heads and require deployments/operators to
select the intended target:
- `fresh@head` for a new empty database;
- `legacy@head` for the existing Flyway/V6 schema.

Do not use the unqualified `alembic upgrade head` when two heads exist.
CI must assert that the labelled heads are unambiguous and each path reaches
the same intended ORM-visible schema. Future schema changes must be authored
for both paths, or moved to a shared follow-on migration mechanism only after
a separately tested design. Do not add a merge revision merely to make
Alembic report one head.

### Fresh-install lineage

Keep the existing `0001_initial`–`0014_category_price_collected_at` chain
as the fresh-install path, labelled `fresh` at its root. Add a forward
compatibility revision after 0014 only after a complete metadata diff is
produced. That revision must make a fresh database expose the same ORM
contract, using additive operations and preserving existing data. It must
not be used to reinterpret preview history.

### Legacy-preview lineage

Introduce a separate root revision, e.g.
`1000_legacy_flyway_v6_baseline`, labelled `legacy`. Its upgrade is a
read-only assertion of the known baseline, not a bulk schema creator. It
must fail closed unless it finds the expected database/schema, Flyway
baseline 5 + V6 history, the expected core table/column/constraint signature,
and no populated Alembic version. It must also assert the known legacy-only
structures rather than dropping or renaming them.

Then add a dedicated forward reconciliation revision, e.g.
`1001_legacy_price_provenance`, that applies only the missing changes for
this lineage:
- add nullable `receipt_scans.category_code` and its FK/backfill;
- add nullable `category_price_observations.collected_at`, leaving existing
  rows NULL;
- preserve ambiguous legacy timestamps under explicit legacy names and add
  clean nullable observed/collected/verified fields;
- make `national_offers.observed_at` nullable and add collection time;
- preserve all legacy-only columns, constraints, indexes and data.

The SQL in
`backend/migrations/sql/preview_reconcile_legacy_schema.sql` already passed
on a temporary branch created directly from preview for the first two
additive changes. It is not yet a complete legacy-lineage migration: it
does not apply timestamp provenance, and its exact-preview guard is
unsuitable as a reusable Alembic revision without deliberate branch-aware
handling.

The legacy baseline must be reached by running its assertion revision on
the target, not by `stamp`. Stamping skips the very assertions that make
the baseline truthful. Do not stamp an earlier revision to bypass missing
DDL.

### Provenance index preservation

The existing `0013_price_timestamp_provenance` revision also needed a
correction: PostgreSQL follows a renamed column in dependent indexes, so the
old price-observation indexes would otherwise continue indexing
`legacy_price_timestamp`. The revision now drops those indexes before the
rename and recreates them on the new `collected_at` column; downgrade restores
the indexes after restoring the old column name. This is a migration-code
change only and has not been executed against any database.

## 4. Baseline assertions and evidence

Before implementing or executing the legacy baseline, capture a schema
fingerprint containing:

- every application table and column, including type, nullability and default;
- primary keys, foreign keys (including delete actions), unique/check
  constraints, indexes and partial-index predicates;
- migration history rows and absence/emptiness of Alembic history;
- row counts for data-bearing tables and selected invariants;
- explicit allowlist of known legacy-only columns/indexes;
- the preview project, branch and database identity.

The assertion should verify structural facts, not depend on volatile row counts
as the sole proof of identity. Data counts remain useful postflight invariants.
The baseline must not alter application data. Any missing pre-baseline schema
must be added in the forward legacy reconciliation revision, not silently
assumed to exist.

## 5. Required implementation and test gates

1. Finish a complete ORM metadata-to-preview schema diff across every mapped
   table. Resolve every missing mapped column and every type/nullability/
   index mismatch explicitly. Separate harmless extra database columns from
   columns required by ORM queries.
2. Confirm all API code paths that access `UserSubmission`; retain the
   legacy fields and do not invent locality links.
3. Keep the two already implemented lineages separate. Do not add a merge
   revision.
4. Test both paths independently:
   - fresh database: upgrade from empty to `fresh@head` and compare the
     resulting ORM-visible schema with metadata;
   - preview-derived disposable branch: run the assertion baseline and
     `legacy@head`, then compare the resulting ORM-visible schema and data
     invariants;
   - never expect either database to traverse the other lineage.
5. Confirm data row counts, old timestamp preservation, NULL semantics,
   foreign keys, defaults, indexes and branch-hours data.
6. Run backend CI against the exact final commit and update the handoff with
   immutable commit and run identifiers.
7. Only then request separate approval to apply the legacy path to preview.
   Production, deployment, merge to main and APK build remain separate
   approval gates.

## 6. Historical design snapshot — superseded

The original discovery-stage status below this heading was superseded by the
implementation and CI evidence in Section 7 and the 22 December handoff audit.
The operative architecture is two separate heads, with `fresh@head` as the
normal new-install target and `legacy@head` reserved for the existing
Flyway/V6 lineage. There is no merge revision. The legacy path still requires
an actual Alembic execution on a disposable preview-derived branch; that
execution has not been completed.

## 7. Implementation update — 21 December 2026

The proposed architecture has now been implemented in code on
`p3-a-remediation` (not yet validated by a completed CI run or by execution
against a preview-derived disposable branch):

- `0001_initial` is labelled `fresh`.
- `0015_fresh_schema_contract` is the fresh-lineage compatibility revision.
  It converges the fresh schema to the ORM contract and uses explicit
  preconditions where the original migrations lack trustworthy coordinates
  or timestamps. It refuses to run on populated fresh-only tables rather
  than fabricating historical values.
- `1000_legacy_flyway_v6_baseline` is the assertion-only `legacy` root.
  It checks the expected `bgprices` database, exact successful Flyway V5/V6
  history, required table/column signature, legacy timestamp layout and
  empty Alembic version table. It does not stamp or alter application tables.
- `1001_legacy_price_provenance` is the legacy forward migration. It adds
  receipt category provenance, adds category-price collection time while
  retaining NULL for all pre-existing rows, preserves ambiguous timestamps
  under explicit legacy names, and widens price-observation numeric precision.
- `0013_price_timestamp_provenance` was corrected so `observed_at` has no
  server default. Only `collected_at` defaults to `now()`; source observation
  dates are never inferred from migration or retrieval time.
- ORM metadata and offline tests were extended for the legacy contract and
  two independent heads. PostgreSQL migration tests now target
  `fresh@head` and compare the resulting schema directly with ORM metadata.

The code revision verified by the correction CI cycle is
`b24e33040f1aee4935de8147d8742e051581398c`. Backend and mobile Actions runs
were automatically triggered by branch pushes; the handoff records their
run IDs and the fact that the backend suite includes `test_price_refresh.py`.
No tests were intentionally dispatched. The connected GitHub integration
does not expose workflow cancellation.

### Remaining validation and authorization

1. Review the current backend/mobile CI results and correct any failures.
2. Perform a fresh-lineage PostgreSQL round trip using the disposable test
   database configured by CI.
3. A user-approved disposable branch was created from preview and then
   deleted, but the environment could not execute Alembic (no PostgreSQL
   driver/CLI or outbound network route). No migration ran. The remaining
   validation is to run `alembic upgrade legacy@head` in an execution-capable
   environment on a fresh disposable branch, verify schema/data/timestamp
   invariants, then delete that branch.
4. Only after that evidence is accepted should a separate request be made
   for applying the legacy path to preview. Preview execution, production
   changes, deployment, merge to main and APK build remain separate gates.

No Alembic command, preview or production DDL, stamp, deployment, merge or
APK build has been performed as part of this implementation.
