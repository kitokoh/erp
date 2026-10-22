import os

# The root directory of the project
# We assume the app is run from the `erp_project` directory.
# In a real app, this might be more robust.
PROJECT_ROOT = os.getcwd()

# Database URL for SQLite
# The database file will be created in the project's root directory
DATABASE_URL = f"sqlite:///{os.path.join(PROJECT_ROOT, 'erp_app.db')}"
