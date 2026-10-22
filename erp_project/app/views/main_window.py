import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QLabel, QMenuBar, QMenu, QToolBar, QStatusBar
)
from PyQt6.QtGui import QAction, QIcon
from PyQt6.QtCore import Qt, QSize

from app.views.sales_module_view import SalesModuleView


class MainWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle(self.tr("ERP Application"))
        self.setMinimumSize(QSize(800, 600))

        self._create_actions()
        self._create_menu_bar()
        self._create_tool_bars()

        # Central Widget
        self.central_widget = QLabel(self.tr("Welcome to the ERP Application!"))
        self.central_widget.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setCentralWidget(self.central_widget)

    def _create_actions(self):
        # File actions
        self.quit_action = QAction(self.tr("&Exit"), self)
        self.quit_action.triggered.connect(self.close)

        # Help actions
        self.about_action = QAction(self.tr("&About"), self)
        # self.about_action.triggered.connect(self.about) # We will implement this later

        # Module actions
        self.show_sales_module_action = QAction(self.tr("Sales Management"), self)
        self.show_sales_module_action.triggered.connect(self.show_sales_module)

    def _create_menu_bar(self):
        menu_bar = self.menuBar()

        # File menu
        file_menu = menu_bar.addMenu(self.tr("&File"))
        file_menu.addAction(self.quit_action)

        # Modules menu
        modules_menu = menu_bar.addMenu(self.tr("&Modules"))
        modules_menu.addAction(self.show_sales_module_action)

        # Help menu
        help_menu = menu_bar.addMenu(self.tr("&Help"))
        help_menu.addAction(self.about_action)

    def _create_tool_bars(self):
        # File toolbar
        file_tool_bar = self.addToolBar(self.tr("File"))
        file_tool_bar.addAction(self.quit_action)

    def show_sales_module(self):
        """Creates and displays the Sales Module view."""
        sales_view = SalesModuleView(self)
        self.setCentralWidget(sales_view)
