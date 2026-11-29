import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QStackedWidget, QFrame
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from modules.sentinel import SentinelWidget
from modules.forensics import ForensicsWidget
from modules.netscope import NetScopeWidget
from modules.vulnlab import VulnLabWidget
from modules.edr_lite import EDRLiteWidget
from modules.baseline import BaselineWidget

APP_NAME = "MR.DOTEXE // CYBER SUITE"
GITHUB = "https://github.com/MrDotExe"

STYLE = """
QWidget { background: #09090c; color: #e8e8ed; font-family: Segoe UI, Arial; font-size: 10pt; }
QMainWindow { background: #09090c; }
QFrame#Sidebar { background: #101015; border-right: 1px solid #29202a; }
QLabel#Brand { color: #f4f4f6; font-size: 20pt; font-weight: 900; letter-spacing: 2px; }
QLabel#SubBrand { color: #a8a0aa; font-size: 8pt; letter-spacing: 3px; }
QLabel#PageTitle { color: #ff344f; font-size: 19pt; font-weight: 800; }
QLabel#Muted { color: #98939e; }
QPushButton { background: #17171e; border: 1px solid #34242b; border-radius: 8px; padding: 10px 12px; text-align: left; color: #d8d5dc; }
QPushButton:hover { background: #29141b; border: 1px solid #a9233a; color: white; }
QPushButton:checked { background: #4a101d; border: 1px solid #ff344f; color: white; font-weight: 700; }
QPushButton#Primary { background: #a81731; border: 1px solid #ff405b; color: white; font-weight: 700; text-align: center; }
QPushButton#Primary:hover { background: #c51d3b; }
QLineEdit, QTextEdit, QPlainTextEdit, QComboBox, QSpinBox { background: #111117; border: 1px solid #332832; border-radius: 7px; padding: 8px; selection-background-color: #a81731; }
QTextEdit, QPlainTextEdit { font-family: Consolas, monospace; }
QTableWidget { background: #111117; alternate-background-color: #17171e; border: 1px solid #332832; gridline-color: #2c252d; }
QHeaderView::section { background: #21151c; color: #ff8b9c; padding: 7px; border: none; }
QProgressBar { background: #17171e; border: 1px solid #332832; border-radius: 5px; text-align: center; }
QProgressBar::chunk { background: #bd1e3d; border-radius: 4px; }
QTabWidget::pane { border: 1px solid #332832; border-radius: 8px; }
QStatusBar { background: #101015; color: #938d98; }
"""

PAGES = [
    ("OVERVIEW", None),
    ("01  SENTINEL", SentinelWidget),
    ("02  FORENSICS", ForensicsWidget),
    ("03  NETSCOPE", NetScopeWidget),
    ("04  VULNLAB", VulnLabWidget),
    ("05  EDR-LITE", EDRLiteWidget),
    ("06  BASELINE", BaselineWidget),
]

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(APP_NAME)
        self.resize(1420, 900)
        self.setMinimumSize(1100, 720)
        shell = QWidget()
        layout = QHBoxLayout(shell)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        sidebar = QFrame()
        sidebar.setObjectName("Sidebar")
        sidebar.setFixedWidth(245)
        side = QVBoxLayout(sidebar)
        side.setContentsMargins(18, 24, 18, 18)
        side.setSpacing(10)

        brand = QLabel("MR.DOTEXE")
        brand.setObjectName("Brand")
        sub = QLabel("CYBER SUITE  /  DESKTOP")
        sub.setObjectName("SubBrand")
        side.addWidget(brand)
        side.addWidget(sub)
        side.addSpacing(24)

        self.stack = QStackedWidget()
        self.nav_buttons = []
        for index, (name, widget_class) in enumerate(PAGES):
            button = QPushButton(name)
            button.setCheckable(True)
            button.clicked.connect(lambda checked=False, i=index: self.navigate(i))
            side.addWidget(button)
            self.nav_buttons.append(button)
            if index == 0:
                page = self.overview()
            else:
                page = widget_class()
            self.stack.addWidget(page)

        side.addStretch()
        watermark = QLabel("BUILT BY MrDotExe\n github.com/MrDotExe")
        watermark.setObjectName("Muted")
        watermark.setTextInteractionFlags(Qt.TextSelectableByMouse)
        side.addWidget(watermark)

        layout.addWidget(sidebar)
        layout.addWidget(self.stack, 1)
        self.setCentralWidget(shell)
        self.statusBar().showMessage("LOCAL WORKSTATION  •  READY  •  Use only on systems you own or are authorized to assess")
        self.navigate(0)

    def overview(self):
        page = QWidget()
        lay = QVBoxLayout(page)
        lay.setContentsMargins(34, 30, 34, 30)
        title = QLabel("SECURITY OPERATIONS CONSOLE")
        title.setObjectName("PageTitle")
        subtitle = QLabel("A modular defensive security workbench for local analysis and authorized assessments.")
        subtitle.setObjectName("Muted")
        lay.addWidget(title)
        lay.addWidget(subtitle)
        lay.addSpacing(18)

        cards = [
            ("01 / SENTINEL", "Log triage, severity filtering, and detection-rule matching."),
            ("02 / FORENSICS", "Hash files, preserve evidence manifests, and inspect metadata."),
            ("03 / NETSCOPE", "Inspect a PCAP file's basic packet metadata without active probing."),
            ("04 / VULNLAB", "Review HTTP security headers for a URL you are authorized to test."),
            ("05 / EDR-LITE", "Inspect local processes and generate a defensive inventory."),
            ("06 / BASELINE", "Run local workstation hygiene checks and export findings."),
        ]
        for heading, desc in cards:
            card = QFrame()
            card.setStyleSheet("QFrame { background:#111117; border:1px solid #332832; border-radius:10px; }")
            cl = QVBoxLayout(card)
            h = QLabel(heading)
            h.setStyleSheet("color:#ff536c;font-weight:800;font-size:11pt;border:0;")
            d = QLabel(desc)
            d.setObjectName("Muted")
            d.setWordWrap(True)
            cl.addWidget(h)
            cl.addWidget(d)
            lay.addWidget(card)
        lay.addStretch()
        foot = QLabel("MR.DOTEXE  •  CYBER SUITE  •  github.com/MrDotExe")
        foot.setObjectName("Muted")
        lay.addWidget(foot)
        return page

    def navigate(self, index):
        self.stack.setCurrentIndex(index)
        for i, button in enumerate(self.nav_buttons):
            button.setChecked(i == index)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet(STYLE)
    app.setFont(QFont("Segoe UI", 10))
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
