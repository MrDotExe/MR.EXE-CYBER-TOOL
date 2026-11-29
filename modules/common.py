from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QHBoxLayout, QPushButton, QFileDialog, QMessageBox
from PySide6.QtCore import Qt
from pathlib import Path

class ToolPage(QWidget):
    def __init__(self, title, description):
        super().__init__()
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(30, 28, 30, 28)
        self.layout.setSpacing(12)
        heading = QLabel(title)
        heading.setObjectName("PageTitle")
        self.layout.addWidget(heading)
        desc = QLabel(description)
        desc.setObjectName("Muted")
        desc.setWordWrap(True)
        self.layout.addWidget(desc)

    def add_export_button(self, callback, label="EXPORT REPORT"):
        button = QPushButton(label)
        button.setObjectName("Primary")
        button.clicked.connect(callback)
        self.layout.addWidget(button)

    def save_text(self, text, suggested="report.txt"):
        path, _ = QFileDialog.getSaveFileName(self, "Save report", suggested, "Text files (*.txt);;All files (*)")
        if path:
            Path(path).write_text(text, encoding="utf-8")
            QMessageBox.information(self, "Export complete", f"Saved:\n{path}")

def section_label(text):
    label = QLabel(text)
    label.setStyleSheet("color:#ff8b9c;font-weight:800;")
    return label
