from sqlalchemy.orm import Session
from models.user_model import User

class UserRepository:        
    def __init__(self, db: Session):                             
        self.db = db                                             

    def get_by_email(self, email: str) -> User | None:           
        return self.db.query(User).filter(User.email == email).first()  

    def create(self, user: User) -> User:                        
        self.db.add(user)                                        
        self.db.commit()                                         
        self.db.refresh(user)                                    
        return user                                              

    # ─── NUEVOS MÉTODOS PARA EL PERFIL Y ADMIN ───

    def get_by_id(self, user_id: int) -> User | None:
        """Busca un usuario por su ID único."""
        return self.db.query(User).filter(User.id == user_id).first()

    def get_all(self) -> list[User]:
        """Retorna la lista de todos los usuarios (RF-07)."""
        return self.db.query(User).all()

    def update(self, user: User) -> User:
        self.db.commit()
        self.db.refresh(user)
        return user