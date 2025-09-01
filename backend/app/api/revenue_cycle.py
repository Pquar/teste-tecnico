from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional, List
from datetime import date

from app.db.database import get_db
from app.core.dependencies import get_current_client
from app.models.revenue_cycle import StageEnum, ClaimStatusEnum
from app.schemas.revenue_cycle import (
    RevenueCycleCreate,
    RevenueCycleUpdate,
    RevenueCycleResponse,
    RevenueCycleList
)
from app.crud import revenue_cycle as crud_revenue_cycle

router = APIRouter()


@router.get("/", response_model=RevenueCycleList)
async def get_revenue_cycles(
    page: int = Query(1, ge=1, description="Número da página"),
    limit: int = Query(10, ge=1, le=100, description="Itens por página"),
    search: Optional[str] = Query(None, description="Busca por patient_id, payer ou procedure_code"),
    patient_id: Optional[str] = Query(None, description="Filtrar por ID do paciente"),
    payer: Optional[str] = Query(None, description="Filtrar por convênio"),
    stage: Optional[StageEnum] = Query(None, description="Filtrar por etapa"),
    claim_status: Optional[ClaimStatusEnum] = Query(None, description="Filtrar por status"),
    db: Session = Depends(get_db),
    current_client = Depends(get_current_client)
):
    """Listar ciclos de receita com paginação e filtros."""
    
    skip = (page - 1) * limit
    
    if search:
        from sqlalchemy import or_
        from app.models.revenue_cycle import RevenueCycle
        
        query = db.query(RevenueCycle).filter(
            or_(
                RevenueCycle.patient_id.ilike(f"%{search}%"),
                RevenueCycle.payer.ilike(f"%{search}%"),
                RevenueCycle.procedure_code.ilike(f"%{search}%")
            )
        )
        
        if stage:
            query = query.filter(RevenueCycle.stage == stage)
        if claim_status:
            query = query.filter(RevenueCycle.claim_status == claim_status)
            
        total = query.count()
        items = query.offset(skip).limit(limit).all()
    else:
        items = crud_revenue_cycle.get_revenue_cycles(
            db=db,
            skip=skip,
            limit=limit,
            patient_id=patient_id,
            payer=payer,
            stage=stage,
            claim_status=claim_status
        )
        
        from app.models.revenue_cycle import RevenueCycle
        query = db.query(RevenueCycle)
        
        if patient_id:
            query = query.filter(RevenueCycle.patient_id == patient_id)
        if payer:
            query = query.filter(RevenueCycle.payer.ilike(f"%{payer}%"))
        if stage:
            query = query.filter(RevenueCycle.stage == stage)
        if claim_status:
            query = query.filter(RevenueCycle.claim_status == claim_status)
            
        total = query.count()
    
    return RevenueCycleList(
        items=items,
        total=total,
        page=page,
        size=limit,
        pages=(total + limit - 1) // limit
    )


@router.get("/{revenue_cycle_id}", response_model=RevenueCycleResponse)
async def get_revenue_cycle(
    revenue_cycle_id: int,
    db: Session = Depends(get_db),
    current_client = Depends(get_current_client)
):
    """Buscar um ciclo de receita específico."""
    
    revenue_cycle = crud_revenue_cycle.get_revenue_cycle(db=db, revenue_cycle_id=revenue_cycle_id)
    
    if not revenue_cycle:
        raise HTTPException(status_code=404, detail="Ciclo de receita não encontrado")
    
    return revenue_cycle


@router.post("/", response_model=RevenueCycleResponse)
async def create_revenue_cycle(
    revenue_cycle: RevenueCycleCreate,
    db: Session = Depends(get_db),
    current_client = Depends(get_current_client)
):
    """Criar um novo ciclo de receita."""
    
    try:
        created_revenue_cycle = crud_revenue_cycle.create_revenue_cycle(
            db=db,
            revenue_cycle=revenue_cycle,
            created_by=current_client.email
        )
        return created_revenue_cycle
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Erro ao criar ciclo de receita: {str(e)}")


@router.put("/{revenue_cycle_id}", response_model=RevenueCycleResponse)
async def update_revenue_cycle(
    revenue_cycle_id: int,
    revenue_cycle_update: RevenueCycleUpdate,
    db: Session = Depends(get_db),
    current_client = Depends(get_current_client)
):
    """Atualizar um ciclo de receita."""
    
    revenue_cycle = crud_revenue_cycle.get_revenue_cycle(db=db, revenue_cycle_id=revenue_cycle_id)
    
    if not revenue_cycle:
        raise HTTPException(status_code=404, detail="Ciclo de receita não encontrado")
    
    try:
        updated_revenue_cycle = crud_revenue_cycle.update_revenue_cycle(
            db=db,
            revenue_cycle_id=revenue_cycle_id,
            revenue_cycle_update=revenue_cycle_update,
            updated_by=current_client.email
        )
        return updated_revenue_cycle
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Erro ao atualizar ciclo de receita: {str(e)}")


@router.delete("/{revenue_cycle_id}")
async def delete_revenue_cycle(
    revenue_cycle_id: int,
    db: Session = Depends(get_db),
    current_client = Depends(get_current_client)
):
    """Excluir um ciclo de receita."""
    
    revenue_cycle = crud_revenue_cycle.get_revenue_cycle(db=db, revenue_cycle_id=revenue_cycle_id)
    
    if not revenue_cycle:
        raise HTTPException(status_code=404, detail="Ciclo de receita não encontrado")
    
    success = crud_revenue_cycle.delete_revenue_cycle(db=db, revenue_cycle_id=revenue_cycle_id)
    
    if not success:
        raise HTTPException(status_code=400, detail="Erro ao excluir ciclo de receita")
    
    return {"message": "Ciclo de receita excluído com sucesso"}


@router.post("/{revenue_cycle_id}/advance-stage", response_model=RevenueCycleResponse)
async def advance_stage(
    revenue_cycle_id: int,
    db: Session = Depends(get_db),
    current_client = Depends(get_current_client)
):
    """Avançar um ciclo para a próxima etapa."""
    
    revenue_cycle = crud_revenue_cycle.get_revenue_cycle(db=db, revenue_cycle_id=revenue_cycle_id)
    
    if not revenue_cycle:
        raise HTTPException(status_code=404, detail="Ciclo de receita não encontrado")
    
    updated_revenue_cycle = crud_revenue_cycle.advance_stage(
        db=db,
        revenue_cycle_id=revenue_cycle_id,
        updated_by=current_client.email
    )
    
    return updated_revenue_cycle


@router.post("/{revenue_cycle_id}/mark-paid", response_model=RevenueCycleResponse)
async def mark_as_paid(
    revenue_cycle_id: int,
    paid_date: date = Query(..., description="Data do pagamento"),
    db: Session = Depends(get_db),
    current_client = Depends(get_current_client)
):
    """Marcar um ciclo como pago."""
    
    revenue_cycle = crud_revenue_cycle.get_revenue_cycle(db=db, revenue_cycle_id=revenue_cycle_id)
    
    if not revenue_cycle:
        raise HTTPException(status_code=404, detail="Ciclo de receita não encontrado")
    
    updated_revenue_cycle = crud_revenue_cycle.mark_as_paid(
        db=db,
        revenue_cycle_id=revenue_cycle_id,
        paid_date=paid_date,
        updated_by=current_client.email
    )
    
    return updated_revenue_cycle


@router.get("/reports/summary")
async def get_summary(
    db: Session = Depends(get_db),
    current_client = Depends(get_current_client)
):
    """Obter resumo estatístico dos ciclos de receita."""
    
    summary = crud_revenue_cycle.get_revenue_cycles_summary(db=db)
    
    return {
        "summary": [
            {
                "stage": item.stage,
                "claim_status": item.claim_status,
                "count": item.count,
                "total_amount": float(item.total_amount) if item.total_amount else 0,
                "avg_amount": float(item.avg_amount) if item.avg_amount else 0
            }
            for item in summary
        ]
    }


@router.get("/reports/overdue")
async def get_overdue(
    current_date: date = Query(default_factory=date.today, description="Data de referência"),
    db: Session = Depends(get_db),
    current_client = Depends(get_current_client)
):
    """Listar ciclos em atraso."""
    
    overdue_cycles = crud_revenue_cycle.get_overdue_revenue_cycles(db=db, current_date=current_date)
    
    return {
        "overdue_cycles": overdue_cycles,
        "count": len(overdue_cycles),
        "reference_date": current_date
    }


@router.get("/reports/by-period")
async def get_by_period(
    start_date: date = Query(..., description="Data inicial"),
    end_date: date = Query(..., description="Data final"),
    db: Session = Depends(get_db),
    current_client = Depends(get_current_client)
):
    """Listar ciclos por período de vencimento."""
    
    cycles_in_period = crud_revenue_cycle.get_revenue_cycles_by_due_date(
        db=db,
        start_date=start_date,
        end_date=end_date
    )
    
    return {
        "cycles": cycles_in_period,
        "count": len(cycles_in_period),
        "period": {
            "start_date": start_date,
            "end_date": end_date
        }
    }
