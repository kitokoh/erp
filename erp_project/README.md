# Professional ERP Application Foundation

This project provides a professional and scalable foundation for a desktop ERP application built with PyQt6. It is architected with best practices to ensure it is robust, maintainable, and ready for future development.

## Core Technologies

-   **UI Framework:** PyQt6
-   **Database ORM:** SQLAlchemy
-   **Database Migrations:** Alembic
-   **Database Engine:** SQLite (ideal for desktop applications)
-   **Password Security:** bcrypt

## Architecture

The project follows the Model-View-Controller (MVC) design pattern to ensure a clear separation of concerns.

-   `app/core`: Core application logic, including database connection and configuration.
-   `app/models`: Contains the SQLAlchemy ORM models (the "M").
-   `app/views`: Contains all UI components like windows and dialogs (the "V").
-   `app/controllers`: Contains the logic connecting models and views (the "C").
-   `app/translations`: Contains files for internationalization.
-   `alembic/`: Contains the database migration scripts.

## Getting Started

### 1. Installation

Clone the repository and install the required dependencies:
```bash
pip install -r requirements.txt
```

### 2. Running the Application

To run the application, execute the main module from the project's root directory (`erp_project`):
```bash
python -m app.main
```

On the first run, the application will automatically:
1.  Create a SQLite database file named `erp_app.db`.
2.  Apply all database migrations to create the necessary tables.
3.  Create a default user with the credentials:
    -   **Username:** `admin`
    -   **Password:** `admin`

You can use these credentials to log in.

## For Developers: Database Migrations

This project uses **Alembic** to manage database schema changes.

When you modify a model in `app/models/` (e.g., add a new table or a new column), you must generate a new migration script.

To do this, run the following command from the project root:
```bash
alembic revision --autogenerate -m "A descriptive message for your change"
```
This will create a new script in the `alembic/versions/` directory. The application will automatically apply this new migration the next time it starts.

## Internationalization

The application is built to be multilingual using `QTranslator`. The UI will be displayed in French if the compiled translation file is present.

To generate the compiled `.qm` file from the source `.ts` file, you may need to install Qt tools (`pip install pyqt6-tools`) and run the following command from the project root:
```bash
lrelease app/translations/app_fr.ts -qm app/translations/app_fr.qm
```
*Note: This step is optional for running the application, which will default to English if the `.qm` file is not found.*
