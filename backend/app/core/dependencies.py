from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
import uuid

from app.db.database import get_db
from app.core.auth import verify_token
from app.models.client import Client

security = HTTPBearer()


def get_current_client(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
) -> Client:
    """Dependency para obter o cliente atual autenticado."""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    token = credentials.credentials
    token_data = verify_token(token)
    
    if token_data is None or token_data.client_id is None:
        raise credentials_exception
    
    from app.crud.client import get_client_by_id
    
    client = get_client_by_id(db, uuid.UUID(token_data.client_id))
    if client is None:
        raise credentials_exception
        
    return client


def get_current_active_client(current_client: Client = Depends(get_current_client)) -> Client:
    """Dependency para obter o cliente atual ativo."""
    return current_client
