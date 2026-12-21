-- PREVIEW ONLY. Prepared from the read-only schema inspection on 2026-12-21.
-- Do not run against production.
--
-- This reconciles only the two confirmed missing pieces (0011 receipt category
-- and category-price collected_at). The full 0001-0012 comparison found legacy
-- schema deviations (including nullable store_branches.locality_id and a
-- divergent user_submissions shape). It deliberately does NOT create an
-- alembic_version table or stamp 0012. Do not follow this with
-- "alembic upgrade head" until those differences and the baseline are reviewed.
--
-- Execute only after a Neon preview restore point/branch has been created and
-- the target project/branch/database have been independently confirmed.
-- Run with psql -v ON_ERROR_STOP=1. The transaction rolls back on any failure.

BEGIN;

SELECT pg_advisory_xact_lock(hashtext('spestoslav-preview-schema-reconciliation-2026-12'));

DO $preflight$
DECLARE
    v_count integer;
    v_version_5 integer;
    v_version_6 integer;
BEGIN
    IF current_database() <> 'bgprices' THEN
        RAISE EXCEPTION 'Wrong database: expected bgprices, got %', current_database();
    END IF;

    IF current_setting('neon.project_id', true) IS DISTINCT FROM 'long-resonance-77491878' THEN
        RAISE EXCEPTION 'Wrong Neon project; this script is restricted to the approved preview project';
    END IF;

    IF current_setting('neon.branch_id', true) IS DISTINCT FROM 'br-soft-dust-bae0ndfr' THEN
        RAISE EXCEPTION 'Wrong Neon branch; this script is restricted to the preview branch';
    END IF;

    IF current_schema() <> 'public' THEN
        RAISE EXCEPTION 'Wrong schema: expected public, got %', current_schema();
    END IF;

    IF to_regclass('public.alembic_version') IS NOT NULL THEN
        RAISE EXCEPTION 'Alembic version table already exists; stop and reconcile history manually';
    END IF;

    IF to_regclass('public.flyway_schema_history') IS NULL THEN
        RAISE EXCEPTION 'Expected legacy Flyway history is missing';
    END IF;

    SELECT count(*) INTO v_version_5
      FROM public.flyway_schema_history
     WHERE version = '5' AND success
       AND description = '<< Flyway Baseline >>';
    SELECT count(*) INTO v_version_6
      FROM public.flyway_schema_history
     WHERE version = '6' AND success
       AND script = 'V6__add_price_note.sql';

    IF v_version_5 <> 1 OR v_version_6 <> 1 THEN
        RAISE EXCEPTION 'Unexpected Flyway history; expected successful baseline v5 and V6 only';
    END IF;

    SELECT count(*) INTO v_count
      FROM public.flyway_schema_history
     WHERE success AND version NOT IN ('5', '6');
    IF v_count <> 0 THEN
        RAISE EXCEPTION 'Unexpected successful Flyway migration entries: %', v_count;
    END IF;

    -- The migration targets must match the inspected legacy schema.
    IF to_regclass('public.receipt_scans') IS NULL
       OR to_regclass('public.store_branches') IS NULL
       OR to_regclass('public.catalog_retailers') IS NULL
       OR to_regclass('public.product_categories') IS NULL
       OR to_regclass('public.category_price_observations') IS NULL
       OR to_regclass('public.kolkostruva_categories') IS NULL THEN
        RAISE EXCEPTION 'One or more expected target/parent tables are missing';
    END IF;

    IF EXISTS (
        SELECT 1 FROM information_schema.columns
         WHERE table_schema='public' AND table_name='receipt_scans'
           AND column_name='category_code'
    ) THEN
        RAISE EXCEPTION 'receipt_scans.category_code already exists; do not apply this script twice';
    END IF;

    IF EXISTS (
        SELECT 1 FROM information_schema.columns
         WHERE table_schema='public' AND table_name='category_price_observations'
           AND column_name='collected_at'
    ) THEN
        RAISE EXCEPTION 'category_price_observations.collected_at already exists; inspect before proceeding';
    END IF;

    -- Confirm the exact pre-existing 0012 table shapes before preserving them.
    IF (SELECT count(*) FROM information_schema.tables
         WHERE table_schema='public' AND table_name IN
         ('branch_hours_schedules','branch_weekly_hours','branch_hours_exceptions')) <> 3 THEN
        RAISE EXCEPTION 'Expected all three pre-existing branch-hours tables';
    END IF;

    IF (SELECT count(*) FROM information_schema.columns
         WHERE table_schema='public' AND (
           (table_name='branch_hours_schedules' AND column_name IN
             ('branch_id','status','source_url','checked_at','effective_from','parser_id','updated_at'))
           OR (table_name='branch_weekly_hours' AND column_name IN
             ('branch_id','weekday','is_closed','opens_at','closes_at'))
           OR (table_name='branch_hours_exceptions' AND column_name IN
             ('id','branch_id','exception_date','label','is_closed','opens_at','closes_at','source_url'))
         )) <> 20 THEN
        RAISE EXCEPTION 'Branch-hours columns differ from migration 0012';
    END IF;

    IF NOT EXISTS (SELECT 1 FROM pg_indexes
                   WHERE schemaname='public' AND indexname='ix_branch_hours_exceptions_date') THEN
        RAISE EXCEPTION 'Missing 0012 branch-hours exception-date index';
    END IF;

    IF NOT EXISTS (SELECT 1 FROM pg_constraint
                   WHERE conname='uq_branch_hours_exception_date'
                     AND conrelid='public.branch_hours_exceptions'::regclass) THEN
        RAISE EXCEPTION 'Missing 0012 branch-hours exception unique constraint';
    END IF;

    IF NOT EXISTS (SELECT 1 FROM pg_constraint
                   WHERE conname='branch_hours_schedules_status_check'
                     AND conrelid='public.branch_hours_schedules'::regclass)
       OR NOT EXISTS (SELECT 1 FROM pg_constraint
                   WHERE conname='branch_weekly_hours_weekday_check'
                     AND conrelid='public.branch_weekly_hours'::regclass)
       OR NOT EXISTS (SELECT 1 FROM pg_constraint
                   WHERE conname='branch_weekly_hours_check'
                     AND conrelid='public.branch_weekly_hours'::regclass)
       OR NOT EXISTS (SELECT 1 FROM pg_constraint
                   WHERE conname='branch_hours_exceptions_check'
                     AND conrelid='public.branch_hours_exceptions'::regclass) THEN
        RAISE EXCEPTION 'One or more 0012 branch-hours CHECK constraints are missing';
    END IF;

    -- Guard against accidental execution against a different dataset.
    IF (SELECT count(*) FROM public.category_price_observations) <> 17862
       OR (SELECT count(*) FROM public.current_prices) <> 3819
       OR (SELECT count(*) FROM public.price_observations) <> 4946
       OR (SELECT count(*) FROM public.national_offers) <> 1017 THEN
        RAISE EXCEPTION 'Preview data-count fingerprint changed; re-audit before applying';
    END IF;
END
$preflight$;

-- Reconcile migration 0011. Existing receipt_scans is empty in the inspected
-- preview, but backfill remains correct if rows arrive before execution.
ALTER TABLE public.receipt_scans
    ADD COLUMN category_code VARCHAR(40);

ALTER TABLE public.receipt_scans
    ADD CONSTRAINT receipt_scans_category_code_fkey
    FOREIGN KEY (category_code)
    REFERENCES public.product_categories(code)
    ON DELETE SET NULL;

UPDATE public.receipt_scans AS receipt
   SET category_code = retailer.category_code
  FROM public.store_branches AS branch
  JOIN public.catalog_retailers AS retailer
    ON retailer.code = branch.retailer_code
 WHERE receipt.branch_id = branch.id
   AND receipt.category_code IS NULL;

-- Reconcile 0014's final schema effect. Existing rows intentionally stay NULL:
-- observed_on is not a collection timestamp. New inserts receive now().
ALTER TABLE public.category_price_observations
    ADD COLUMN collected_at TIMESTAMPTZ;

ALTER TABLE public.category_price_observations
    ALTER COLUMN collected_at SET DEFAULT now();

DO $postflight$
BEGIN
    IF NOT EXISTS (
        SELECT 1 FROM information_schema.columns
         WHERE table_schema='public' AND table_name='receipt_scans'
           AND column_name='category_code' AND data_type='character varying'
           AND is_nullable='YES'
    ) THEN
        RAISE EXCEPTION 'Postcondition failed: receipt_scans.category_code';
    END IF;

    IF NOT EXISTS (
        SELECT 1 FROM pg_constraint
         WHERE conname='receipt_scans_category_code_fkey'
           AND conrelid='public.receipt_scans'::regclass
    ) THEN
        RAISE EXCEPTION 'Postcondition failed: receipt category FK';
    END IF;

    IF NOT EXISTS (
        SELECT 1 FROM information_schema.columns
         WHERE table_schema='public' AND table_name='category_price_observations'
           AND column_name='collected_at' AND data_type='timestamp with time zone'
           AND is_nullable='YES'
           AND column_default LIKE 'now()%'
    ) THEN
        RAISE EXCEPTION 'Postcondition failed: category-price collected_at';
    END IF;

    IF EXISTS (SELECT 1 FROM public.category_price_observations
               WHERE collected_at IS NOT NULL) THEN
        RAISE EXCEPTION 'Existing category-price rows must remain NULL for collected_at';
    END IF;
END
$postflight$;

COMMIT;

-- Expected after a successful, separately approved execution:
--   receipt_scans.category_code exists with FK ON DELETE SET NULL
--   category_price_observations.collected_at exists, nullable, DEFAULT now()
--   all pre-existing category_price_observations rows retain NULL collected_at
--   no Alembic baseline is created by this script
