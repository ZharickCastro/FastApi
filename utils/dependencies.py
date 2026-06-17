from fastapi import Depends, HTTPException, status               # Línea 1
from fastapi.security import OAuth2PasswordBearer                # Línea 2
from sqlalchemy.orm import Session                               # Línea 3

from config.database import get_db                               # Línea 5
from models.user_model import User                               # Línea 6
from utils.security import verify_token                          # Línea 7

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")     # Línea 9


def get_current_user(                                            # Línea 12
    token: str = Depends(oauth2_scheme),                         # Línea 13
    db: Session = Depends(get_db),                               # Línea 14
) -> User:
    payload = verify_token(token)                                # Línea 16
    if payload is None:                                          # Línea 17
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido o expirado",
            headers={"WWW-Authenticate": "Bearer"},
        )

    user_id: str = payload.get("sub")                            # Línea 24
    if user_id is None:                                          # Línea 25
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido",
            headers={"WWW-Authenticate": "Bearer"},
        )

    user = db.query(User).filter(User.id == int(user_id)).first()  # Línea 32
    if user is None:                                             # Línea 33
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuario no encontrado",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return user 