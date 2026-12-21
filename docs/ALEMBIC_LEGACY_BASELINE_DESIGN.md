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
- Do not use `alembic upgrade head` until the legacy lineage and merge are
  implemented, tested on a preview-derived disposable branch, and separately
  approved for preview execution.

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
3. Implement the fresh-install compatibility revision and the legacy
   baseline/reconciliation lineage, then merge the heads.
4. Test both paths independently:
   - fresh database: upgrade from empty to merged head;
   - preview-derived disposable branch: run legacy baseline assertions,
     apply legacy reconciliation, and reach merged head;
   - compare resulting ORM-visible schemas and run backend tests on each.
5. Confirm data row counts, old timestamp preservation, NULL semantics,
   foreign keys, defaults, indexes and branch-hours data.
6. Run backend CI against the exact final commit and update the handoff with
   immutable commit and run identifiers.
7. Only then request separate approval to apply the legacy path to preview.
   Production, deployment, merge to main and APK build remain separate
   approval gates.

## 6. Current status

- ORM mapping adjustments committed on `p3-a-remediation`; not yet CI-tested.
- Additional read-only schema inspection confirmed legacy VARCHAR lengths are column-specific and were checked against
  information_schema; locality coordinates are NOT NULL, branch
  retailer/city/locality-type fields are NOT NULL, and price-observation
  currency is PostgreSQL CHAR(3) (confirmed by information_schema and the
  4,946 existing EUR rows). The ORM pass was adjusted to reflect those types/nullability.
- The initial proposed merge of the two migration roots was rejected as
  unsafe. The design now specifies separately labelled `fresh@head` and
  `legacy@head` targets; no merge revision.
- The two-column reconciliation SQL passed on a preview-derived disposable
  branch; the temporary branch was deleted and original preview remained
  unchanged.
- No Alembic baseline, compatibility migration, or merge revision has been
  implemented yet.
- No Alembic command, preview DDL, production access, deployment, merge or APK
  build was performed as part of this design work.

The next safe step is a complete metadata diff and a focused ORM mapping test.
Do not infer that this design is ready to execute merely because the earlier
two-column SQL test passed.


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

The exact code revision recorded in the handoff is
`c8564a9a076432891a1ca4d98359feaf8c9b1661`. Backend and mobile Actions runs
were automatically triggered by branch pushes; the handoff records their
run IDs and the fact that the backend suite includes `test_price_refresh.py`.
No tests were intentionally dispatched. The connected GitHub integration
does not expose workflow cancellation.

### Remaining validation and authorization

1. Review the current backend/mobile CI results and correct any failures.
2. Perform a fresh-lineage PostgreSQL round trip using the disposable test
   database configured by CI.
3. After the code-level checks pass, request explicit approval to create a
   **new temporary Neon branch directly from preview**, execute
   `legacy@head` there, verify schema/data/timestamp invariants, then delete
   the temporary branch. The previous disposable-branch approval is not
   assumed to authorize another branch.
4. Only after that evidence is accepted should a separate request be made
   for applying the legacy path to preview. Preview execution, production
   changes, deployment, merge to main and APK build remain separate gates.

No Alembic command, preview or production DDL, stamp, deployment, merge or
APK build has been performed as part of this implementation.
