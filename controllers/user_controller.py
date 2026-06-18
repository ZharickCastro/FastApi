from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session

from config.database import get_db
from utils.dependencies import get_current_user
from models.user_model import User
from schemas.user_schema import UserResponse, UserUpdate, PasswordChangeRequest, UserRoleUpdate
from services.user_service import UserService

router = APIRouter(
    prefix="/users",
    tags=["Usuarios / Perfil"]
)

@router.get("/me", response_model=UserResponse)
def get_my_profile(current_user: User = Depends(get_current_user)):
    return current_user


@router.put("/me", response_model=UserResponse)
def update_my_profile(
    user_data: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    service = UserService(db)
    return service.update_profile(current_user.id, user_data)


@router.post("/me/change-password", status_code=status.HTTP_200_OK)
def change_password(
    password_data: PasswordChangeRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    service = UserService(db)
    return service.change_password(current_user.id, password_data)


@router.get("", response_model=list[UserResponse])
def list_all_users(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No tiene permisos para realizar esta acción"
        )
    service = UserService(db)
    return service.get_all_users()


@router.put("/{user_id}/role", response_model=UserResponse)
def change_user_role(
    user_id: int,
    role_data: UserRoleUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No tiene permisos para realizar esta acción"
        )
    service = UserService(db)
    return service.change_role(user_id, role_data.role)