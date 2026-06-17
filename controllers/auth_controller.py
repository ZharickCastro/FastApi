from fastapi import APIRouter, Depends, status                   # Línea 1
from sqlalchemy.orm import Session                               # Línea 2

from config.database import get_db                               # Línea 4
from schemas.user_schema import UserCreate, UserResponse, LoginRequest, Token         # Línea 5
from services.auth_service import AuthService                    # Línea 6

router = APIRouter(prefix="/auth", tags=["Autenticación"])       # Línea 8


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)  # Línea 11
def register(user_data: UserCreate, db: Session = Depends(get_db)):  # Línea 12
    service = AuthService(db)                                    # Línea 13
    return service.register(user_data)                           # Línea 14\


@router.post("/login", response_model=Token)
def login(login_data: LoginRequest, db: Session = Depends(get_db)):
    service = AuthService(db)
    return service.login(login_data)