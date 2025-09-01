"""Add additional indexes and constraints for performance

Revision ID: 002_add_indexes
Revises: 001_initial
Create Date: 2025-01-01 11:00:00.000000

"""
from alembic import op
import sqlalchemy as sa


revision = '002_add_indexes'
down_revision = '001_initial'
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_index(
        'ix_revenue_cycles_stage_status', 
        'revenue_cycles', 
        ['stage', 'claim_status']
    )
    
    op.create_index(
        'ix_revenue_cycles_due_date', 
        'revenue_cycles', 
        ['due_date']
    )
    
    op.create_index(
        'ix_revenue_cycles_procedure_code', 
        'revenue_cycles', 
        ['procedure_code']
    )
    
    # Índice para consultas por pagador
    op.create_index(
        'ix_revenue_cycles_payer', 
        'revenue_cycles', 
        ['payer']
    )
    
    # Adicionar constraint para garantir que paid_date seja posterior a created_at quando preenchido
    op.create_check_constraint(
        'ck_revenue_cycles_paid_date_valid',
        'revenue_cycles',
        'paid_date IS NULL OR paid_date >= created_at::date'
    )


def downgrade() -> None:
    # Remover constraint
    op.drop_constraint('ck_revenue_cycles_paid_date_valid', 'revenue_cycles', type_='check')
    
    # Remover índices
    op.drop_index('ix_revenue_cycles_payer', table_name='revenue_cycles')
    op.drop_index('ix_revenue_cycles_procedure_code', table_name='revenue_cycles')
    op.drop_index('ix_revenue_cycles_due_date', table_name='revenue_cycles')
    op.drop_index('ix_revenue_cycles_stage_status', table_name='revenue_cycles')
