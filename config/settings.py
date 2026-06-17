import os                          # Línea 1
from dotenv import load_dotenv     # Línea 2

load_dotenv()        
              # Línea 4
DATABASE_URL: str = os.getenv(
    "DATABASE_URL",
    "sqlite:///./mybackendproject.db"
)

SECRET_KEY: str = os.getenv("SECRET_KEY", "dev-secret-key-cambiar-en-produccion")  # Línea 11
ALGORITHM: str = os.getenv("ALGORITHM", "HS256")                                   # Línea 12
ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))  # Línea 13
