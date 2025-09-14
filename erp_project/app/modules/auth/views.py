from PyQt6.QtWidgets import (
    QDialog, QLineEdit, QPushButton, QVBoxLayout, QFormLayout, QMessageBox
)
from PyQt6.QtCore import pyqtSignal

class LoginDialog(QDialog):
    """
    Login Dialog View.
    It emits a 'login_attempt' signal with username and password.
    """
    login_attempt = pyqtSignal(str, str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle(self.tr("Login"))

        # Widgets
        self.username_input = QLineEdit()
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)

        self.login_button = QPushButton(self.tr("Login"))
        self.cancel_button = QPushButton(self.tr("Cancel"))

        # Layout
        layout = QVBoxLayout()
        form_layout = QFormLayout()
        form_layout.addRow(self.tr("Username:"), self.username_input)
        form_layout.addRow(self.tr("Password:"), self.password_input)

        layout.addLayout(form_layout)
        layout.addWidget(self.login_button)
        layout.addWidget(self.cancel_button)

        self.setLayout(layout)

        # Connections
        self.login_button.clicked.connect(self.on_login_clicked)
        self.cancel_button.clicked.connect(self.reject)

    def on_login_clicked(self):
        """
        Handles the login button click.
        It validates input and accepts the dialog if valid.
        """
        if not self.username_input.text() or not self.password_input.text():
            QMessageBox.warning(self, self.tr("Input Error"), self.tr("Username and password cannot be empty."))
        else:
            # The dialog's job is just to accept. The controller will fetch the values.
            self.accept()

    def get_credentials(self):
        """
        Returns the entered credentials.

        Returns:
            tuple: A tuple containing the username and password.
        """
        return (self.username_input.text(), self.password_input.text())
