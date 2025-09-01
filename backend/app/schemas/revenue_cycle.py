from pydantic import BaseModel, Field
from typing import Optional
from datetime import date, datetime
from decimal import Decimal
from app.models.revenue_cycle import StageEnum, ClaimStatusEnum


class RevenueCycleBase(BaseModel):
    patient_id: str = Field(..., description="ID do paciente")
    payer: str = Field(..., description="Nome do convênio/pagador")
    procedure_code: str = Field(..., description="Código do procedimento (TUSS/CBHPM)")
    amount: Decimal = Field(..., gt=0, description="Valor do procedimento")
    stage: StageEnum = Field(default=StageEnum.PRE_AUTH, description="Etapa atual do ciclo")
    claim_status: ClaimStatusEnum = Field(default=ClaimStatusEnum.OPEN, description="Status da conta/fatura")
    due_date: date = Field(..., description="Data de vencimento do pagamento")
    paid_date: Optional[date] = Field(None, description="Data em que o pagamento foi efetuado")
    notes: Optional[str] = Field(None, description="Observações adicionais")
    original_amount: Optional[Decimal] = Field(None, gt=0, description="Valor original antes de ajustes")
    invoice_number: Optional[str] = Field(None, max_length=50, description="Número da fatura/conta")


class RevenueCycleCreate(RevenueCycleBase):
    pass


class RevenueCycleUpdate(BaseModel):
    patient_id: Optional[str] = None
    payer: Optional[str] = None
    procedure_code: Optional[str] = None
    amount: Optional[Decimal] = Field(None, gt=0)
    stage: Optional[StageEnum] = None
    claim_status: Optional[ClaimStatusEnum] = None
    due_date: Optional[date] = None
    paid_date: Optional[date] = None
    notes: Optional[str] = None
    original_amount: Optional[Decimal] = Field(None, gt=0)
    invoice_number: Optional[str] = Field(None, max_length=50)


class RevenueCycleResponse(RevenueCycleBase):
    id: int
    created_at: datetime
    updated_at: datetime
    created_by: Optional[str] = None
    updated_by: Optional[str] = None

    class Config:
        from_attributes = True


class RevenueCycleList(BaseModel):
    items: list[RevenueCycleResponse]
    total: int
    page: int
    size: int
    pages: int
