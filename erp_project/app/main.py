import sys
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import QTranslator, QLibraryInfo, QLocale
from app.views.main_window import MainWindow
from alembic.config import Config
from alembic import command
from app.modules.auth.controller import LoginController
from app.modules.auth.views import LoginDialog
from app.modules.auth.service import UserService
from app.core.database import SessionLocal
from app.models.user_model import User

def run_database_migrations():
    """Applies any pending database migrations."""
    print("Checking for database migrations...")
    try:
        alembic_cfg = Config("alembic.ini")
        command.upgrade(alembic_cfg, "head")
        print("Database is up to date.")
    except Exception as e:
        print(f"Error running database migrations: {e}")

def create_default_user_if_needed():
    """Checks if any user exists, and creates an admin if not."""
    db = SessionLocal()
    try:
        user_count = db.query(User).count()
        if user_count == 0:
            print("No users found. Creating default admin user...")
            admin_user = User(username="admin")
            admin_user.set_password("admin")
            db.add(admin_user)
            db.commit()
            print("Default admin user created.")
    finally:
        db.close()

def main():
    """Main function to run the application."""
    # --- Database Migrations ---
    run_database_migrations()

    app = QApplication(sys.argv)

    # --- Internationalization Setup ---
    translator = QTranslator(app)

    translation_path = "app/translations/app_fr.qm"
    if translator.load(translation_path):
        app.installTranslator(translator)
    else:
        print(f"Warning: Could not load translation file '{translation_path}'")

    # --- End Internationalization Setup ---

    # Create a default user if the database is empty
    create_default_user_if_needed()

    # --- Dependency Injection Setup ---
    user_service = UserService()
    login_view = LoginDialog()
    login_controller = LoginController(view=login_view, user_service=user_service)
    # --- End Dependency Injection Setup ---

    if login_controller.show_login():
        window = MainWindow()
        window.show()
        sys.exit(app.exec())
    else:
        sys.exit(0)

if __name__ == '__main__':
    main()
