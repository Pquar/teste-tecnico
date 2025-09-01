"""Initial migration - Create revenue_cycles table

Revision ID: 001_initial
Revises: 
Create Date: 2025-01-01 10:00:00.000000

"""
from alembic import op
import sqlalchemy as sa


revision = '001_initial'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("""
        DO $$ BEGIN
            IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'stageenum') THEN
                CREATE TYPE stageenum AS ENUM ('PRE_AUTH', 'ATTENDANCE', 'BILLING', 'ADJUDICATION', 'PAYMENT');
            END IF;
        END $$;
    """)
    
    op.execute("""
        DO $$ BEGIN
            IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'claimstatusenum') THEN
                CREATE TYPE claimstatusenum AS ENUM ('OPEN', 'DENIED', 'APPROVED', 'PAID', 'CANCELLED');
            END IF;
        END $$;
    """)
    
    op.execute("""
        CREATE TABLE revenue_cycles (
            id SERIAL PRIMARY KEY,
            patient_id VARCHAR NOT NULL,
            payer VARCHAR NOT NULL,
            procedure_code VARCHAR NOT NULL,
            amount NUMERIC(10,2) NOT NULL,
            stage stageenum NOT NULL,
            claim_status claimstatusenum NOT NULL,
            due_date DATE NOT NULL,
            paid_date DATE,
            notes TEXT,
            created_at TIMESTAMPTZ DEFAULT NOW(),
            updated_at TIMESTAMPTZ DEFAULT NOW()
        );
    """)
    
    op.create_index(op.f('ix_revenue_cycles_id'), 'revenue_cycles', ['id'], unique=False)
    op.create_index(op.f('ix_revenue_cycles_patient_id'), 'revenue_cycles', ['patient_id'], unique=False)


def downgrade() -> None:
    op.execute("DROP INDEX IF EXISTS ix_revenue_cycles_patient_id;")
    op.execute("DROP INDEX IF EXISTS ix_revenue_cycles_id;")
    
    op.execute("DROP TABLE IF EXISTS revenue_cycles;")
    
    op.execute("DROP TYPE IF EXISTS claimstatusenum;")
    op.execute("DROP TYPE IF EXISTS stageenum;")
