from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from datetime import datetime
import uuid


class ClientBase(BaseModel):
    nome: str = Field(..., min_length=2, max_length=255, description="Nome completo do cliente")
    email: EmailStr = Field(..., description="Email do cliente")


class ClientCreate(ClientBase):
    senha: str = Field(..., min_length=6, description="Senha do cliente (mínimo 6 caracteres)")


class ClientLogin(BaseModel):
    email: EmailStr = Field(..., description="Email do cliente")
    senha: str = Field(..., description="Senha do cliente")


class ClientResponse(ClientBase):
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ClientWithToken(ClientResponse):
    token: str = Field(..., description="Token de acesso JWT")


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int = Field(..., description="Tempo de expiração em segundos")


class TokenData(BaseModel):
    email: Optional[str] = None
    client_id: Optional[str] = None
