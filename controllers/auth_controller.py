from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from config.database import get_db
from models.user_model import User
from schemas.user_schema import UserCreate, UserResponse, TokenResponse
from utils.segurity import hash_password, verify_password, create_access_token

router = APIRouter(
    prefix="/auth",
    tags=["Autenticación"]
)

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register_user(user_data: UserCreate, db: Session = Depends(get_db)):
    """RF-01: Registra un nuevo usuario en el sistema con la contraseña encriptada."""
    # Verificar si el correo ya existe
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El correo electrónico ya está registrado"
        )
    
    # Encriptar la contraseña antes de guardar
    hashed_pwd = hash_password(user_data.password)
    
    # Se utiliza 'hashed_password' de acuerdo a tu modelo de base de datos
    new_user = User(
        email=user_data.email,
        full_name=user_data.full_name,
        hashed_password=hashed_pwd, 
        role="user"
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@router.post("/login", response_model=TokenResponse)
def login_user(
    form_data: OAuth2PasswordRequestForm = Depends(), 
    db: Session = Depends(get_db)
):
    """RF-02 / RF-03: Autentica al usuario y devuelve el token de acceso JWT."""
    # Buscar al usuario por correo usando el username del formulario
    user = db.query(User).filter(User.email == form_data.username).first()
    
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Correo o contraseña incorrectos",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # CORREGIDO: Llamamos a la función enviando solo el diccionario 'data'
    # para evitar el conflicto con el parámetro 'expires_delta'
    access_token = create_access_token(
        data={"sub": str(user.id)}
    )
    
    return {
        "access_token": access_token, 
        "token_type": "bearer"
    }