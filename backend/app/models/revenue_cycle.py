from sqlalchemy import Column, Integer, String, Numeric, Date, DateTime, Text, Enum as SQLEnum
from sqlalchemy.sql import func
from app.db.database import Base
import enum


class StageEnum(enum.Enum):
    PRE_AUTH = "PRE_AUTH"
    ATTENDANCE = "ATTENDANCE"
    BILLING = "BILLING"
    ADJUDICATION = "ADJUDICATION"
    PAYMENT = "PAYMENT"


class ClaimStatusEnum(enum.Enum):
    OPEN = "OPEN"
    DENIED = "DENIED"
    APPROVED = "APPROVED"
    PAID = "PAID"
    CANCELLED = "CANCELLED"


class RevenueCycle(Base):
    __tablename__ = "revenue_cycles"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(String, nullable=False, index=True)
    payer = Column(String, nullable=False)
    procedure_code = Column(String, nullable=False)
    amount = Column(Numeric(10, 2), nullable=False)
    stage = Column(SQLEnum(StageEnum), nullable=False, default=StageEnum.PRE_AUTH)
    claim_status = Column(SQLEnum(ClaimStatusEnum), nullable=False, default=ClaimStatusEnum.OPEN)
    due_date = Column(Date, nullable=False)
    paid_date = Column(Date, nullable=True)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    created_by = Column(String(100), nullable=True)
    updated_by = Column(String(100), nullable=True)
    original_amount = Column(Numeric(10, 2), nullable=True)
    invoice_number = Column(String(50), nullable=True, unique=True)

    def __repr__(self):
        return f"<RevenueCycle(id={self.id}, patient_id='{self.patient_id}', stage='{self.stage}')>"
