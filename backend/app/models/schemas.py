from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import date, datetime
from decimal import Decimal
from app.models.revenue_cycle import StageEnum, ClaimStatusEnum


class RevenueCycleBase(BaseModel):
    patient_id: str = Field(..., description="ID do paciente")
    payer: str = Field(..., description="Nome do convênio/pagador")
    procedure_code: str = Field(..., description="Código do procedimento (TUSS/CBHPM)")
    amount: Decimal = Field(..., ge=0, description="Valor do procedimento")
    stage: StageEnum = Field(default=StageEnum.PRE_AUTH, description="Etapa atual do ciclo")
    claim_status: ClaimStatusEnum = Field(default=ClaimStatusEnum.OPEN, description="Status da conta/fatura")
    due_date: date = Field(..., description="Data de vencimento do pagamento")
    paid_date: Optional[date] = Field(None, description="Data em que o pagamento foi efetuado")
    notes: Optional[str] = Field(None, description="Observações adicionais")


class RevenueCycleCreate(RevenueCycleBase):
    """Schema para criação de um novo ciclo de receita"""
    pass


class RevenueCycleUpdate(BaseModel):
    """Schema para atualização de um ciclo de receita"""
    patient_id: Optional[str] = None
    payer: Optional[str] = None
    procedure_code: Optional[str] = None
    amount: Optional[Decimal] = Field(None, ge=0)
    stage: Optional[StageEnum] = None
    claim_status: Optional[ClaimStatusEnum] = None
    due_date: Optional[date] = None
    paid_date: Optional[date] = None
    notes: Optional[str] = None


class RevenueCycleResponse(RevenueCycleBase):
    """Schema para resposta da API"""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    created_at: datetime
    updated_at: datetime


class RevenueCycleList(BaseModel):
    """Schema para lista paginada de ciclos de receita"""
    items: list[RevenueCycleResponse]
    total: int
    page: int
    per_page: int
    total_pages: int
