# ERP Application Project

This is the initial project structure for a desktop ERP application built with PyQt6.

## Architecture

The project follows the Model-View-Controller (MVC) design pattern to ensure a clear separation of concerns and scalability.

-   **app/models**: Contains the data logic and business objects.
-   **app/views**: Contains all UI components (windows, dialogs, widgets).
-   **app/controllers**: Contains the logic that connects the models and the views.
-   **app/resources**: Contains static resources like images and icons.
-   **app/translations**: Contains files for internationalization.

## Running the Application

1.  Install the required dependencies:
    ```bash
    pip install -r requirements.txt
    ```

2.  (Optional but Recommended) Generate the translation file (see Internationalization section below).

3.  Run the application from the `erp_project` directory:
    ```bash
    python -m app.main
    ```

## Internationalization

The application is built to be multilingual.

### How it Works

-   All user-facing strings in the code are wrapped in `tr()` calls.
-   The text is extracted into a `.ts` (Translation Source) file located in `app/translations`. This file is a human-readable XML file.
-   This `.ts` file must be compiled into a binary `.qm` (Qt Message) file, which is what the application loads at runtime.

### Generating the `.qm` File

The development environment for this agent has restrictions that prevent it from running the necessary Qt tools (`lrelease`) to compile the `.ts` file.

You can easily generate it on your local machine if you have Qt tools installed.

1.  **Install Qt Tools:** Make sure you have the Qt development tools for your platform. For Python, you can often get them with:
    ```bash
    pip install pyqt6-tools
    ```
    (Note: This may require a specific version of PyQt6 to be compatible).

2.  **Run `lrelease`:** From the root of the `erp_project` directory, run the following command:
    ```bash
    lrelease app/translations/app_fr.ts -qm app/translations/app_fr.qm
    ```

This will generate the `app_fr.qm` file, and the application will automatically pick it up on the next run and display the UI in French.
