-- Additive feedback inbox schema for the imported spestoslav-fresh database.
-- This is NOT an Alembic revision. The destination records migration marker
-- 0015_fresh_schema_contract, which is not present in the current repository's
-- Alembic graph. Apply only after explicit owner approval and a verified backup.

CREATE TABLE IF NOT EXISTS public.feedback_submissions (
    id UUID PRIMARY KEY,
    name VARCHAR(120) NOT NULL,
    email VARCHAR(254) NOT NULL,
    phone VARCHAR(40),
    message TEXT NOT NULL,
    source VARCHAR(40) NOT NULL DEFAULT 'mobile_app',
    email_hash VARCHAR(64) NOT NULL,
    source_hash VARCHAR(64) NOT NULL,
    delivery_status VARCHAR(16) NOT NULL DEFAULT 'PENDING',
    delivery_attempts SMALLINT NOT NULL DEFAULT 0,
    next_attempt_at TIMESTAMPTZ,
    last_attempt_at TIMESTAMPTZ,
    last_error VARCHAR(300),
    submitted_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT ck_feedback_delivery_status
        CHECK (delivery_status IN ('PENDING', 'SENT', 'FAILED')),
    CONSTRAINT ck_feedback_attempts_nonnegative
        CHECK (delivery_attempts >= 0)
);

CREATE INDEX IF NOT EXISTS ix_feedback_delivery_due
    ON public.feedback_submissions (delivery_status, next_attempt_at, submitted_at);
CREATE INDEX IF NOT EXISTS ix_feedback_email_recent
    ON public.feedback_submissions (email_hash, submitted_at);
CREATE INDEX IF NOT EXISTS ix_feedback_source_recent
    ON public.feedback_submissions (source_hash, submitted_at);
