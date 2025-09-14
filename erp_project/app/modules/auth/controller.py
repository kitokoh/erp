from PyQt6.QtWidgets import QMessageBox
from app.modules.auth.views import LoginDialog
from app.modules.auth.service import UserService

class LoginController:
    """
    Controller for the login process.
    It orchestrates the interaction between the LoginDialog and the UserService.
    """
    def __init__(self, view: LoginDialog, user_service: UserService):
        self._view = view
        self._user_service = user_service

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

                if self._user_service.authenticate_user(username, password):
                    QMessageBox.information(self._view, self._view.tr("Success"), self._view.tr("Login successful!"))
                    return True
                else:
                    QMessageBox.warning(self._view, self._view.tr("Error"), self._view.tr("Invalid username or password."))
            else:
                # User cancelled the dialog
                return False
