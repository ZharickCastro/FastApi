from datetime import datetime                                    # Línea 1

from pydantic import BaseModel, EmailStr                         # Línea 3


class UserCreate(BaseModel):                                     # Línea 6
    email: str                                                   # Línea 7
    full_name: str                                               # Línea 8
    password: str                                                # Línea 9


class UserResponse(BaseModel):                                   # Línea 12
    id: int                                                      # Línea 13
    email: str                                                   # Línea 14
    full_name: str                                               # Línea 15
    is_active: bool                                              # Línea 16
    role: str                                                    # Línea 17
    created_at: datetime                                         # Línea 18

    model_config = {"from_attributes": True}                     # Línea 20s

class LoginRequest(BaseModel):
    email: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"