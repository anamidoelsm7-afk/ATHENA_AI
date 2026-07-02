from sqlalchemy.orm import Session

from app.database.models import User
from app.database.repositories.base_repository import BaseRepository


class UserRepository(BaseRepository):
    def __init__(self, db: Session):
        super().__init__(db)

    def create(self, username, email, password_hash):
        user = User(
            username=username,
            email=email,
            password_hash=password_hash,
        )
        return self.add(user)

    def get_by_id(self, user_id):
        return self.db.query(User).filter(User.id == user_id).first()

    def get_by_username(self, username):
        return self.db.query(User).filter(User.username == username).first()

    def get_all(self):
        return self.db.query(User).all()

    def update(self, user):
        self.db.commit()
        self.db.refresh(user)
        return user
