"""Add a durable inbox for user feedback without enabling email delivery."""

from pathlib import Path

from alembic import op

from migrations.sql_file import execute_sql_file

revision = "0011_feedback_submissions"
down_revision = "0010_category_prices"
branch_labels = None
depends_on = None


def upgrade():
    execute_sql_file(Path(__file__).resolve().parents[1] / "sql/0011_feedback_submissions.sql")


def downgrade():
    op.drop_index("ix_feedback_source_recent", table_name="feedback_submissions")
    op.drop_index("ix_feedback_email_recent", table_name="feedback_submissions")
    op.drop_index("ix_feedback_delivery_due", table_name="feedback_submissions")
    op.drop_table("feedback_submissions")
