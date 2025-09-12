import bcrypt
from sqlalchemy import Column, Integer, String
from app.core.database import Base

class User(Base):
    """
    SQLAlchemy User Model.
    Represents the 'users' table in the database.
    """
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)

    def set_password(self, password: str):
        """
        Hashes the password and sets it.
        """
        password_bytes = password.encode('utf-8')
        salt = bcrypt.gensalt()
        self.hashed_password = bcrypt.hashpw(password_bytes, salt).decode('utf-8')

    def check_password(self, password: str) -> bool:
        """
        Checks if the provided password matches the stored hash.
        """
        password_bytes = password.encode('utf-8')
        hashed_password_bytes = self.hashed_password.encode('utf-8')
        return bcrypt.checkpw(password_bytes, hashed_password_bytes)

    def __repr__(self):
        return f"<User(username='{self.username}')>"
