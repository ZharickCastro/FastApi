from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from models.user_model import User
from schemas.user_schema import UserUpdate, PasswordChangeRequest
from repositories.user_repository import UserRepository
from utils.segurity import verify_password, hash_password 


class UserService:

    def __init__(self, db: Session):
        self.user_repository = UserRepository(db)

    def update_profile(self, user_id: int, user_data: UserUpdate):
        user = self.user_repository.get_by_id(user_id)
        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado")

        if user_data.email is not None and user_data.email != user.email:
            existing_user = self.user_repository.get_by_email(user_data.email)
            if existing_user:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="El correo electrónico ya está registrado por otro usuario"
                )
            user.email = user_data.email

        if user_data.full_name is not None:
            user.full_name = user_data.full_name

        return self.user_repository.update(user)

    def change_password(self, user_id: int, password_data: PasswordChangeRequest):
        user = self.user_repository.get_by_id(user_id)
        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado")

        if not verify_password(password_data.current_password, user.password):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="La contraseña actual es incorrecta"
            )

        user.password = hash_password(password_data.new_password)
        self.user_repository.update(user)
        
        return {"message": "Contraseña actualizada exitosamente"}

    def get_all_users(self):
        return self.user_repository.get_all()

    def change_role(self, user_id: int, new_role: str):
        if new_role not in ["user", "admin"]:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El rol especificado no es válido. Use 'user' o 'admin'."
            )

        user = self.user_repository.get_by_id(user_id)
        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado")

        user.role = new_role
        return self.user_repository.update(user)