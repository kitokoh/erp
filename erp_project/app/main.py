import sys
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import QTranslator, QLibraryInfo, QLocale
from app.views.main_window import MainWindow
from app.models.user_model import UserModel
from app.controllers.login_controller import LoginController

def main():
    """Main function to run the application."""
    app = QApplication(sys.argv)

    # --- Internationalization Setup ---
    translator = QTranslator(app)

    # For demonstration, we explicitly load the French translation.
    # A more robust solution would detect the system's locale.
    translation_path = "app/translations/app_fr.qm" # This path is relative to the CWD
    if translator.load(translation_path):
        app.installTranslator(translator)
    else:
        print(f"Warning: Could not load translation file '{translation_path}'")

    # --- End Internationalization Setup ---

    user_model = UserModel()
    login_controller = LoginController(user_model)

    if login_controller.show_login():
        window = MainWindow()
        window.show()
        sys.exit(app.exec())
    else:
        sys.exit(0)

if __name__ == '__main__':
    main()
