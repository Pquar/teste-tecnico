from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import os

from app.db.database import get_db
from app.models.revenue_cycle import StageEnum, ClaimStatusEnum

app = FastAPI(
    title="Revenue Cycle Management API",
    description="API para gestão do ciclo de receita hospitalar",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

origins = [
    "http://localhost:3000",
    "http://frontend:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def read_root():
    """Endpoint raiz da API."""
    return {
        "message": "Revenue Cycle Management API",
        "version": "1.0.0",
        "status": "running",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check(db: Session = Depends(get_db)):
    """Verificar saúde da aplicação e conectividade com o banco."""
    try:
        from sqlalchemy import text
        db.execute(text("SELECT 1"))
        db_status = "connected"
    except Exception as e:
        db_status = f"error: {str(e)}"
    
    return {
        "status": "healthy",
        "database": db_status,
        "environment": os.getenv("NODE_ENV", "development")
    }


@app.get("/enums")
async def get_enums():
    """Obter valores dos enums disponíveis."""
    return {
        "stages": [stage.value for stage in StageEnum],
        "claim_statuses": [status.value for status in ClaimStatusEnum]
    }


from app.api.auth import router as auth_router
from app.api.revenue_cycle import router as revenue_cycle_router

app.include_router(auth_router, prefix="/api/v1/auth", tags=["authentication"])
app.include_router(revenue_cycle_router, prefix="/api/v1/revenue-cycles", tags=["revenue-cycle"])


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)