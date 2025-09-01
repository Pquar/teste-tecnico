"""Add audit fields and business rules enhancements

Revision ID: 003_audit_enhancements
Revises: 002_add_indexes
Create Date: 2025-01-01 12:00:00.000000

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '003_audit_enhancements'
down_revision = '002_add_indexes'
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Adicionar campos de auditoria
    op.add_column('revenue_cycles', sa.Column('created_by', sa.String(100), nullable=True))
    op.add_column('revenue_cycles', sa.Column('updated_by', sa.String(100), nullable=True))
    
    # Adicionar campo para valor original (antes de ajustes/glosas)
    op.add_column('revenue_cycles', sa.Column('original_amount', sa.Numeric(precision=10, scale=2), nullable=True))
    
    # Adicionar campo para número da conta/fatura
    op.add_column('revenue_cycles', sa.Column('invoice_number', sa.String(50), nullable=True))
    
    # Adicionar trigger para atualizar updated_at automaticamente
    op.execute("""
        CREATE OR REPLACE FUNCTION update_updated_at_column()
        RETURNS TRIGGER AS $$
        BEGIN
            NEW.updated_at = NOW();
            RETURN NEW;
        END;
        $$ language 'plpgsql';
    """)
    
    op.execute("""
        CREATE TRIGGER update_revenue_cycles_updated_at 
        BEFORE UPDATE ON revenue_cycles 
        FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
    """)
    
    # Adicionar índice para invoice_number (único quando não nulo)
    op.create_index(
        'ix_revenue_cycles_invoice_number', 
        'revenue_cycles', 
        ['invoice_number'],
        unique=True,
        postgresql_where=sa.text('invoice_number IS NOT NULL')
    )
    
    # Adicionar constraint para garantir que original_amount seja positivo quando preenchido
    op.create_check_constraint(
        'ck_revenue_cycles_original_amount_positive',
        'revenue_cycles',
        'original_amount IS NULL OR original_amount > 0'
    )


def downgrade() -> None:
    # Remover constraint
    op.drop_constraint('ck_revenue_cycles_original_amount_positive', 'revenue_cycles', type_='check')
    
    # Remover índice
    op.drop_index('ix_revenue_cycles_invoice_number', table_name='revenue_cycles')
    
    # Remover trigger e função
    op.execute("DROP TRIGGER IF EXISTS update_revenue_cycles_updated_at ON revenue_cycles;")
    op.execute("DROP FUNCTION IF EXISTS update_updated_at_column();")
    
    # Remover colunas
    op.drop_column('revenue_cycles', 'invoice_number')
    op.drop_column('revenue_cycles', 'original_amount')
    op.drop_column('revenue_cycles', 'updated_by')
    op.drop_column('revenue_cycles', 'created_by')
