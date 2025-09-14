from app.models.user_model import User
from app.core.database import SessionLocal

class UserService:
    """
    Service layer for user-related business logic.
    """
    def authenticate_user(self, username: str, password: str) -> bool:
        """
        Authenticates a user based on username and password.

        Args:
            username: The user's username.
            password: The user's password.

        Returns:
            True if authentication is successful, False otherwise.
        """
        db_session = SessionLocal()
        try:
            user = db_session.query(User).filter(User.username == username).first()
            if user and user.check_password(password):
                return True
            return False
        finally:
            db_session.close()
