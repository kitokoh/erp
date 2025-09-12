from PyQt6.QtWidgets import QMessageBox
from app.models.user_model import User
from app.views.login_dialog import LoginDialog
from app.core.database import SessionLocal

class LoginController:
    """
    Controller for the login process.
    It orchestrates the interaction between the LoginDialog and the database via SQLAlchemy.
    """
    def __init__(self):
        self._view = LoginDialog()

    def show_login(self) -> bool:
        """
        Displays the login dialog and handles the authentication process.

        Returns:
            bool: True if the user is successfully authenticated, False otherwise.
        """
        while True:
            result = self._view.exec()

            if result == LoginDialog.DialogCode.Accepted:
                username, password = self._view.get_credentials()

                db_session = SessionLocal()
                try:
                    user = db_session.query(User).filter(User.username == username).first()

                    if user and user.check_password(password):
                        QMessageBox.information(self._view, self._view.tr("Success"), self._view.tr("Login successful!"))
                        return True
                    else:
                        QMessageBox.warning(self._view, self._view.tr("Error"), self._view.tr("Invalid username or password."))
                finally:
                    db_session.close()
            else:
                # User cancelled the dialog
                return False
