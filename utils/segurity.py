from datetime import datetime, timedelta, timezone              # Línea 1

from jose import JWTError, jwt                                   # Línea 3
from passlib.context import CryptContext                         # Línea 4

from config.settings import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")  # Línea 3


def hash_password(password: str) -> str:                         # Línea 6
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:  # Línea 10
    return pwd_context.verify(plain_password, hashed_password)

def create_access_token(data: dict) -> str:                      # Línea 20
    to_encode = data.copy()                                      # Línea 21
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)  # Línea 22
    to_encode.update({"exp": expire})                            # Línea 23
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)  # Línea 24


def verify_token(token: str) -> dict | None:                    # Línea 27
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])  # Línea 29
        return payload                                           # Línea 30
    except JWTError:                                             # Línea 31
        return None 