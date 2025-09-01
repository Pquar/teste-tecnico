from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import timedelta

from app.db.database import get_db
from app.schemas.client import ClientCreate, ClientLogin, ClientResponse, ClientWithToken, Token
from app.crud.client import create_client, authenticate_client, update_client_token, get_client_by_email
from app.core.auth import create_access_token, get_token_expires_in, ACCESS_TOKEN_EXPIRE_MINUTES
from app.core.dependencies import get_current_active_client
from app.models.client import Client

router = APIRouter()


@router.post("/register", response_model=ClientWithToken, status_code=status.HTTP_201_CREATED)
def register_client(client: ClientCreate, db: Session = Depends(get_db)):
    """
    Registrar um novo cliente.
    
    - **nome**: Nome completo do cliente
    - **email**: Email único do cliente  
    - **senha**: Senha com pelo menos 6 caracteres
    
    Retorna o cliente criado com token de acesso.
    """
    try:
        db_client = create_client(db=db, client=client)
        
        access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"sub": db_client.email, "client_id": str(db_client.id)},
            expires_delta=access_token_expires
        )
        
        update_client_token(db=db, client_id=db_client.id, token=access_token)
        
        return ClientWithToken(
            id=db_client.id,
            nome=db_client.nome,
            email=db_client.email,
            created_at=db_client.created_at,
            updated_at=db_client.updated_at,
            token=access_token
        )
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro interno do servidor"
        )


@router.post("/login", response_model=Token)
def login_client(client_login: ClientLogin, db: Session = Depends(get_db)):
    """
    Fazer login de cliente.
    
    - **email**: Email do cliente
    - **senha**: Senha do cliente
    
    Retorna token de acesso JWT.
    """
    client = authenticate_client(db, client_login.email, client_login.senha)
    if not client:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email ou senha incorretos",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": client.email, "client_id": str(client.id)},
        expires_delta=access_token_expires
    )
    
    update_client_token(db=db, client_id=client.id, token=access_token)
    
    return Token(
        access_token=access_token,
        token_type="bearer",
        expires_in=get_token_expires_in()
    )


@router.get("/me", response_model=ClientResponse)
def get_current_client_info(current_client: Client = Depends(get_current_active_client)):
    """
    Obter informações do cliente autenticado.
    
    Requer token de autenticação no header Authorization: Bearer <token>
    """
    return ClientResponse(
        id=current_client.id,
        nome=current_client.nome,
        email=current_client.email,
        created_at=current_client.created_at,
        updated_at=current_client.updated_at
    )


@router.post("/logout")
def logout_client(
    current_client: Client = Depends(get_current_active_client),
    db: Session = Depends(get_db)
):
    """
    Fazer logout do cliente (invalidar token).
    
    Requer token de autenticação no header Authorization: Bearer <token>
    """
    update_client_token(db=db, client_id=current_client.id, token=None)
    
    return {"message": "Logout realizado com sucesso"}


@router.get("/validate-token")
def validate_token(current_client: Client = Depends(get_current_active_client)):
    """
    Validar se o token atual é válido.
    
    Requer token de autenticação no header Authorization: Bearer <token>
    """
    return {
        "valid": True,
        "client_id": str(current_client.id),
        "email": current_client.email
    }
