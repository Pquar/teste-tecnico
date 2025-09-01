from sqlalchemy.orm import Session
from typing import Optional
import uuid

from app.models.client import Client
from app.schemas.client import ClientCreate
from app.core.auth import get_password_hash, verify_password


def get_client_by_email(db: Session, email: str) -> Optional[Client]:
    """Buscar cliente por email."""
    return db.query(Client).filter(Client.email == email).first()


def get_client_by_id(db: Session, client_id: uuid.UUID) -> Optional[Client]:
    """Buscar cliente por ID."""
    return db.query(Client).filter(Client.id == client_id).first()


def create_client(db: Session, client: ClientCreate) -> Client:
    """Criar um novo cliente."""
    existing_client = get_client_by_email(db, client.email)
    if existing_client:
        raise ValueError("Email já está cadastrado")
    
    hashed_password = get_password_hash(client.senha)
    
    db_client = Client(
        nome=client.nome,
        email=client.email,
        senha_hash=hashed_password
    )
    
    db.add(db_client)
    db.commit()
    db.refresh(db_client)
    return db_client


def authenticate_client(db: Session, email: str, password: str) -> Optional[Client]:
    """Autenticar cliente com email e senha."""
    client = get_client_by_email(db, email)
    if not client:
        return None
    if not verify_password(password, client.senha_hash):
        return None
    return client


def update_client_token(db: Session, client_id: uuid.UUID, token: str) -> Optional[Client]:
    """Atualizar token do cliente."""
    client = get_client_by_id(db, client_id)
    if client:
        client.token = token
        db.commit()
        db.refresh(client)
    return client


def get_clients(db: Session, skip: int = 0, limit: int = 100) -> list[Client]:
    """Listar clientes (para admin)."""
    return db.query(Client).offset(skip).limit(limit).all()


def delete_client(db: Session, client_id: uuid.UUID) -> bool:
    """Deletar cliente."""
    client = get_client_by_id(db, client_id)
    if client:
        db.delete(client)
        db.commit()
        return True
    return False
