"""seed_initial_data

Revision ID: ab60ddd5f1fb
Revises: 004_clients_table
Create Date: 2025-09-01 03:07:39.992911

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.sql import table, column
from sqlalchemy import String, Integer, Numeric, DateTime, Date
import uuid
from datetime import date, datetime
from decimal import Decimal

revision = 'ab60ddd5f1fb'
down_revision = '004_clients_table'
branch_labels = None
depends_on = None


def upgrade() -> None:
    connection = op.get_bind()
    result = connection.execute(
        sa.text("SELECT COUNT(*) FROM clients WHERE email = 'user@example.com'")
    ).scalar()
    
    if result == 0:
        clients_table = table(
            'clients',
            column('id', String),
            column('nome', String),
            column('email', String),
            column('senha_hash', String),
            column('created_at', DateTime),
            column('updated_at', DateTime)
        )
        
        password_hash = "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBRu.Nd7XCr.NC"
        
        current_time = datetime.utcnow()
        client_id = str(uuid.uuid4())
        
        op.bulk_insert(clients_table, [
            {
                'id': client_id,
                'nome': 'Usuario Exemplo',
                'email': 'user@example.com',
                'senha_hash': password_hash,
                'created_at': current_time,
                'updated_at': current_time
            }
        ])
    
    result = connection.execute(
        sa.text("SELECT COUNT(*) FROM revenue_cycles WHERE created_by = 'user@example.com'")
    ).scalar()
    
    if result == 0:
        revenue_cycles_table = table(
            'revenue_cycles',
            column('id', Integer),
            column('patient_id', String),
            column('payer', String),
            column('procedure_code', String),
            column('amount', Numeric),
            column('stage', String),
            column('claim_status', String),
            column('due_date', Date),
            column('paid_date', Date),
            column('notes', String),
            column('original_amount', Numeric),
            column('invoice_number', String),
            column('created_by', String),
            column('created_at', DateTime),
            column('updated_at', DateTime)
        )
        
        current_time = datetime.utcnow()
        
        revenue_cycles_data = [
            {
                'patient_id': 'PAC001',
                'payer': 'Unimed',
                'procedure_code': '40101012',
                'amount': Decimal('250.00'),
                'stage': 'PRE_AUTH',
                'claim_status': 'OPEN',
                'due_date': date(2025, 9, 15),
                'paid_date': None,
                'notes': 'Consulta cardiológica - aguardando autorização',
                'original_amount': Decimal('250.00'),
                'invoice_number': 'INV001',
                'created_by': 'user@example.com',
                'created_at': current_time,
                'updated_at': current_time
            },
            {
                'patient_id': 'PAC002',
                'payer': 'Bradesco Saúde',
                'procedure_code': '40301090',
                'amount': Decimal('180.50'),
                'stage': 'ATTENDANCE',
                'claim_status': 'OPEN',
                'due_date': date(2025, 9, 20),
                'paid_date': None,
                'notes': 'Exame de ultrassom',
                'original_amount': Decimal('180.50'),
                'invoice_number': 'INV002',
                'created_by': 'user@example.com',
                'created_at': current_time,
                'updated_at': current_time
            },
            {
                'patient_id': 'PAC003',
                'payer': 'SulAmérica',
                'procedure_code': '20101015',
                'amount': Decimal('450.00'),
                'stage': 'BILLING',
                'claim_status': 'APPROVED',
                'due_date': date(2025, 9, 10),
                'paid_date': None,
                'notes': 'Cirurgia menor - faturamento enviado',
                'original_amount': Decimal('500.00'),
                'invoice_number': 'INV003',
                'created_by': 'user@example.com',
                'created_at': current_time,
                'updated_at': current_time
            },
            {
                'patient_id': 'PAC004',
                'payer': 'Amil',
                'procedure_code': '30301015',
                'amount': Decimal('85.00'),
                'stage': 'ADJUDICATION',
                'claim_status': 'APPROVED',
                'due_date': date(2025, 9, 8),
                'paid_date': None,
                'notes': 'Exames laboratoriais em adjudicação',
                'original_amount': Decimal('85.00'),
                'invoice_number': 'INV004',
                'created_by': 'user@example.com',
                'created_at': current_time,
                'updated_at': current_time
            },
            {
                'patient_id': 'PAC005',
                'payer': 'Porto Seguro',
                'procedure_code': '40101012',
                'amount': Decimal('200.00'),
                'stage': 'PAYMENT',
                'claim_status': 'PAID',
                'due_date': date(2025, 9, 5),
                'paid_date': date(2025, 9, 1),
                'notes': 'Consulta paga',
                'original_amount': Decimal('200.00'),
                'invoice_number': 'INV005',
                'created_by': 'user@example.com',
                'created_at': current_time,
                'updated_at': current_time
            },
            {
                'patient_id': 'PAC006',
                'payer': 'NotreDame Intermédica',
                'procedure_code': '40201020',
                'amount': Decimal('320.00'),
                'stage': 'PRE_AUTH',
                'claim_status': 'DENIED',
                'due_date': date(2025, 9, 18),
                'paid_date': None,
                'notes': 'Procedimento negado - solicitar recurso',
                'original_amount': Decimal('320.00'),
                'invoice_number': 'INV006',
                'created_by': 'user@example.com',
                'created_at': current_time,
                'updated_at': current_time
            },
            {
                'patient_id': 'PAC007',
                'payer': 'Unimed',
                'procedure_code': '50101010',
                'amount': Decimal('120.00'),
                'stage': 'ATTENDANCE',
                'claim_status': 'OPEN',
                'due_date': date(2025, 9, 22),
                'paid_date': None,
                'notes': 'Fisioterapia - aguardando documentação',
                'original_amount': Decimal('120.00'),
                'invoice_number': 'INV007',
                'created_by': 'user@example.com',
                'created_at': current_time,
                'updated_at': current_time
            },
            {
                'patient_id': 'PAC008',
                'payer': 'Bradesco Saúde',
                'procedure_code': '40101030',
                'amount': Decimal('380.00'),
                'stage': 'BILLING',
                'claim_status': 'APPROVED',
                'due_date': date(2025, 9, 12),
                'paid_date': None,
                'notes': 'Consulta especializada faturada',
                'original_amount': Decimal('380.00'),
                'invoice_number': 'INV008',
                'created_by': 'user@example.com',
                'created_at': current_time,
                'updated_at': current_time
            },
            {
                'patient_id': 'PAC009',
                'payer': 'SulAmérica',
                'procedure_code': '60101005',
                'amount': Decimal('150.00'),
                'stage': 'PAYMENT',
                'claim_status': 'PAID',
                'due_date': date(2025, 9, 3),
                'paid_date': date(2025, 9, 1),
                'notes': 'Terapia paga em dia',
                'original_amount': Decimal('150.00'),
                'invoice_number': 'INV009',
                'created_by': 'user@example.com',
                'created_at': current_time,
                'updated_at': current_time
            },
            {
                'patient_id': 'PAC010',
                'payer': 'Amil',
                'procedure_code': '40201050',
                'amount': Decimal('680.00'),
                'stage': 'ADJUDICATION',
                'claim_status': 'OPEN',
                'due_date': date(2025, 9, 5),
                'paid_date': None,
                'notes': 'Exame de imagem complexo em análise',
                'original_amount': Decimal('750.00'),
                'invoice_number': 'INV010',
                'created_by': 'user@example.com',
                'created_at': current_time,
                'updated_at': current_time
            }
        ]
        
        op.bulk_insert(revenue_cycles_table, revenue_cycles_data)


def downgrade() -> None:
    op.execute("DELETE FROM revenue_cycles WHERE created_by = 'user@example.com'")
    op.execute("DELETE FROM clients WHERE email = 'user@example.com'")
