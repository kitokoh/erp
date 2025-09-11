from PyQt6.QtWidgets import QMessageBox
from app.models.user_model import UserModel
from app.views.login_dialog import LoginDialog

class LoginController:
    """
    Controller for the login process.
    It orchestrates the interaction between the LoginDialog and the UserModel.
    """
    def __init__(self, user_model: UserModel):
        self._user_model = user_model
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
                if self._user_model.check_credentials(username, password):
                    QMessageBox.information(self._view, self._view.tr("Success"), self._view.tr("Login successful!"))
                    return True
                else:
                    QMessageBox.warning(self._view, self._view.tr("Error"), self._view.tr("Invalid username or password."))
            else:
                # User cancelled the dialog
                return False
