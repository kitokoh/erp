from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout
from PyQt6.QtCore import Qt

class SalesModuleView(QWidget):
    """
    A placeholder view for a future ERP module.
    This serves as a template for creating new modules.
    """
    def __init__(self, parent=None):
        super().__init__(parent)

        # Layout
        layout = QVBoxLayout()
        self.setLayout(layout)

        # Title Label
        title_label = QLabel(self.tr("Sales Management Module"))
        font = title_label.font()
        font.setPointSize(24)
        title_label.setFont(font)
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Placeholder text
        placeholder_label = QLabel(self.tr("This is a placeholder for the sales management module content."))
        placeholder_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(title_label)
        layout.addWidget(placeholder_label)

        # Add some spacing
        layout.addStretch()
