"""Add branch-level opening hours with source provenance and exceptions."""

from alembic import op

revision = "0012_branch_working_hours"
down_revision = "0011_receipt_categories"
branch_labels = None
depends_on = None


def upgrade():
    op.execute("""
        CREATE TABLE branch_hours_schedules (
            branch_id UUID PRIMARY KEY REFERENCES store_branches(id) ON DELETE CASCADE,
            status VARCHAR(24) NOT NULL DEFAULT 'VERIFIED'
                CHECK (status IN ('VERIFIED', 'STALE', 'UNAVAILABLE', 'NOT_PUBLISHED')),
            source_url VARCHAR(1000) NOT NULL,
            checked_at TIMESTAMPTZ NOT NULL,
            effective_from DATE,
            parser_id VARCHAR(100) NOT NULL,
            updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
        )
    """)
    op.execute("""
        CREATE TABLE branch_weekly_hours (
            branch_id UUID NOT NULL REFERENCES branch_hours_schedules(branch_id) ON DELETE CASCADE,
            weekday SMALLINT NOT NULL CHECK (weekday BETWEEN 0 AND 6),
            is_closed BOOLEAN NOT NULL DEFAULT FALSE,
            opens_at TIME,
            closes_at TIME,
            PRIMARY KEY (branch_id, weekday),
            CHECK (
                (is_closed AND opens_at IS NULL AND closes_at IS NULL)
                OR
                (NOT is_closed AND opens_at IS NOT NULL AND closes_at IS NOT NULL)
            )
        )
    """)
    op.execute("""
        CREATE TABLE branch_hours_exceptions (
            id UUID PRIMARY KEY,
            branch_id UUID NOT NULL REFERENCES branch_hours_schedules(branch_id) ON DELETE CASCADE,
            exception_date DATE NOT NULL,
            label VARCHAR(160) NOT NULL,
            is_closed BOOLEAN NOT NULL DEFAULT FALSE,
            opens_at TIME,
            closes_at TIME,
            source_url VARCHAR(1000) NOT NULL,
            CONSTRAINT uq_branch_hours_exception_date UNIQUE (branch_id, exception_date),
            CHECK (
                (is_closed AND opens_at IS NULL AND closes_at IS NULL)
                OR
                (NOT is_closed AND opens_at IS NOT NULL AND closes_at IS NOT NULL)
            )
        )
    """)
    op.execute("""
        CREATE INDEX ix_branch_hours_exceptions_date
        ON branch_hours_exceptions(exception_date)
    """)


def downgrade():
    op.drop_index("ix_branch_hours_exceptions_date", table_name="branch_hours_exceptions")
    op.drop_table("branch_hours_exceptions")
    op.drop_table("branch_weekly_hours")
    op.drop_table("branch_hours_schedules")
