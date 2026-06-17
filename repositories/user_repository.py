from sqlalchemy.orm import Session                               # Línea 1

from models.user_model import User                               # Línea 3


class UserRepository:                                            # Línea 6
    def __init__(self, db: Session):                             # Línea 7
        self.db = db                                             # Línea 8

    def get_by_email(self, email: str) -> User | None:           # Línea 10
        return self.db.query(User).filter(User.email == email).first()  # Línea 11

    def create(self, user: User) -> User:                        # Línea 13
        self.db.add(user)                                        # Línea 14
        self.db.commit()                                         # Línea 15
        self.db.refresh(user)                                    # Línea 16
        return user                                              # Línea 17