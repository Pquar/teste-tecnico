from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from typing import List, Optional
from datetime import date

from app.models.revenue_cycle import RevenueCycle, StageEnum, ClaimStatusEnum
from app.schemas.revenue_cycle import RevenueCycleCreate, RevenueCycleUpdate


def create_revenue_cycle(db: Session, revenue_cycle: RevenueCycleCreate, created_by: Optional[str] = None) -> RevenueCycle:
    """Criar um novo ciclo de receita."""
    db_revenue_cycle = RevenueCycle(
        **revenue_cycle.model_dump(),
        created_by=created_by
    )
    db.add(db_revenue_cycle)
    db.commit()
    db.refresh(db_revenue_cycle)
    return db_revenue_cycle


def get_revenue_cycle(db: Session, revenue_cycle_id: int) -> Optional[RevenueCycle]:
    """Buscar um ciclo de receita por ID."""
    return db.query(RevenueCycle).filter(RevenueCycle.id == revenue_cycle_id).first()


def get_revenue_cycles(
    db: Session, 
    skip: int = 0, 
    limit: int = 100,
    patient_id: Optional[str] = None,
    payer: Optional[str] = None,
    stage: Optional[StageEnum] = None,
    claim_status: Optional[ClaimStatusEnum] = None
) -> List[RevenueCycle]:
    """Buscar ciclos de receita com filtros opcionais."""
    query = db.query(RevenueCycle)
    
    if patient_id:
        query = query.filter(RevenueCycle.patient_id == patient_id)
    if payer:
        query = query.filter(RevenueCycle.payer.ilike(f"%{payer}%"))
    if stage:
        query = query.filter(RevenueCycle.stage == stage)
    if claim_status:
        query = query.filter(RevenueCycle.claim_status == claim_status)
    
    return query.offset(skip).limit(limit).all()


def get_revenue_cycles_by_due_date(
    db: Session, 
    start_date: date, 
    end_date: date
) -> List[RevenueCycle]:
    """Buscar ciclos de receita por período de vencimento."""
    return db.query(RevenueCycle).filter(
        and_(
            RevenueCycle.due_date >= start_date,
            RevenueCycle.due_date <= end_date
        )
    ).all()


def get_overdue_revenue_cycles(db: Session, current_date: date) -> List[RevenueCycle]:
    """Buscar ciclos de receita em atraso (vencidos e não pagos)."""
    return db.query(RevenueCycle).filter(
        and_(
            RevenueCycle.due_date < current_date,
            RevenueCycle.paid_date.is_(None),
            RevenueCycle.claim_status.in_([ClaimStatusEnum.OPEN, ClaimStatusEnum.APPROVED])
        )
    ).all()


def update_revenue_cycle(
    db: Session, 
    revenue_cycle_id: int, 
    revenue_cycle_update: RevenueCycleUpdate,
    updated_by: Optional[str] = None
) -> Optional[RevenueCycle]:
    """Atualizar um ciclo de receita."""
    db_revenue_cycle = db.query(RevenueCycle).filter(RevenueCycle.id == revenue_cycle_id).first()
    
    if db_revenue_cycle:
        update_data = revenue_cycle_update.model_dump(exclude_unset=True)
        if updated_by:
            update_data["updated_by"] = updated_by
            
        for field, value in update_data.items():
            setattr(db_revenue_cycle, field, value)
        
        db.commit()
        db.refresh(db_revenue_cycle)
    
    return db_revenue_cycle


def delete_revenue_cycle(db: Session, revenue_cycle_id: int) -> bool:
    """Excluir um ciclo de receita."""
    db_revenue_cycle = db.query(RevenueCycle).filter(RevenueCycle.id == revenue_cycle_id).first()
    
    if db_revenue_cycle:
        db.delete(db_revenue_cycle)
        db.commit()
        return True
    
    return False


def get_revenue_cycles_summary(db: Session):
    """Obter resumo estatístico dos ciclos de receita."""
    from sqlalchemy import func
    
    return db.query(
        RevenueCycle.stage,
        RevenueCycle.claim_status,
        func.count(RevenueCycle.id).label('count'),
        func.sum(RevenueCycle.amount).label('total_amount'),
        func.avg(RevenueCycle.amount).label('avg_amount')
    ).group_by(
        RevenueCycle.stage, 
        RevenueCycle.claim_status
    ).all()


def advance_stage(db: Session, revenue_cycle_id: int, updated_by: Optional[str] = None) -> Optional[RevenueCycle]:
    """Avançar um ciclo de receita para a próxima etapa."""
    db_revenue_cycle = db.query(RevenueCycle).filter(RevenueCycle.id == revenue_cycle_id).first()
    
    if not db_revenue_cycle:
        return None
    
    stage_progression = {
        StageEnum.PRE_AUTH: StageEnum.ATTENDANCE,
        StageEnum.ATTENDANCE: StageEnum.BILLING,
        StageEnum.BILLING: StageEnum.ADJUDICATION,
        StageEnum.ADJUDICATION: StageEnum.PAYMENT,
        StageEnum.PAYMENT: StageEnum.PAYMENT
    }
    
    next_stage = stage_progression.get(db_revenue_cycle.stage)
    
    if next_stage and next_stage != db_revenue_cycle.stage:
        db_revenue_cycle.stage = next_stage
        if updated_by:
            db_revenue_cycle.updated_by = updated_by
        
        if next_stage == StageEnum.PAYMENT:
            db_revenue_cycle.claim_status = ClaimStatusEnum.APPROVED
            
        db.commit()
        db.refresh(db_revenue_cycle)
    
    return db_revenue_cycle


def mark_as_paid(
    db: Session, 
    revenue_cycle_id: int, 
    paid_date: date,
    updated_by: Optional[str] = None
) -> Optional[RevenueCycle]:
    """Marcar um ciclo como pago."""
    db_revenue_cycle = db.query(RevenueCycle).filter(RevenueCycle.id == revenue_cycle_id).first()
    
    if db_revenue_cycle:
        db_revenue_cycle.paid_date = paid_date
        db_revenue_cycle.claim_status = ClaimStatusEnum.PAID
        db_revenue_cycle.stage = StageEnum.PAYMENT
        if updated_by:
            db_revenue_cycle.updated_by = updated_by
        
        db.commit()
        db.refresh(db_revenue_cycle)
    
    return db_revenue_cycle
