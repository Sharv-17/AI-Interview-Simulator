"""allow the exited interview status

An interview can now be ended early by the candidate (status "exited"). It is
terminal and cannot be continued. Only the status check constraint changes; no
existing row is rewritten.

Downgrade maps any exited interview to "completed" so the old constraint can be
restored without deleting history.

Revision ID: 0004
Revises: 0003
Create Date: 2026-12-26 00:00:00.000000
"""
from alembic import op

revision = "0004"
down_revision = "0003"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.drop_constraint("ck_interview_status", "interview_sessions", type_="check")
    op.create_check_constraint(
        "ck_interview_status",
        "interview_sessions",
        "status in ('active','completed','exited')",
    )


def downgrade() -> None:
    op.execute("UPDATE interview_sessions SET status = 'completed' WHERE status = 'exited'")
    op.drop_constraint("ck_interview_status", "interview_sessions", type_="check")
    op.create_check_constraint(
        "ck_interview_status",
        "interview_sessions",
        "status in ('active','completed')",
    )
