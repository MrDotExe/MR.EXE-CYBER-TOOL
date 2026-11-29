import platform, datetime
from PySide6.QtWidgets import QPushButton, QTextEdit, QTableWidget, QTableWidgetItem, QHeaderView
from .common import ToolPage, section_label

class EDRLiteWidget(ToolPage):
    def __init__(self):
        super().__init__("MR.DOTEXE EDR-LITE", "Read-only local process inventory. No process injection, persistence, evasion, or remote control.")
        self.layout.addWidget(section_label("LOCAL PROCESS INVENTORY"))
        refresh = QPushButton("REFRESH PROCESS LIST"); refresh.setObjectName("Primary"); refresh.clicked.connect(self.refresh)
        self.layout.addWidget(refresh)
        self.table = QTableWidget(0, 4)
        self.table.setHorizontalHeaderLabels(["PID", "PROCESS", "USERNAME", "MEMORY (MB)"])
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        self.layout.addWidget(self.table, 1)
        self.output = QTextEdit(); self.output.setReadOnly(True); self.output.setMaximumHeight(90)
        self.layout.addWidget(self.output)
        self.add_export_button(self.export, "EXPORT PROCESS INVENTORY")
        self.refresh()

    def refresh(self):
        try:
            import psutil
            rows = []
            for p in psutil.process_iter(["pid", "name", "username", "memory_info"]):
                try:
                    info = p.info
                    mem = round(info["memory_info"].rss / (1024*1024), 1) if info.get("memory_info") else 0
                    rows.append((info.get("pid"), info.get("name") or "", info.get("username") or "", mem))
                except (psutil.AccessDenied, psutil.NoSuchProcess):
                    continue
            rows.sort(key=lambda x: str(x[1]).lower())
            self.table.setRowCount(len(rows))
            for r, vals in enumerate(rows):
                for c, val in enumerate(vals): self.table.setItem(r, c, QTableWidgetItem(str(val)))
            self.rows = rows
            self.output.setPlainText(f"{len(rows)} visible processes • {platform.platform()} • {datetime.datetime.now().isoformat(timespec='seconds')}")
        except Exception as e:
            self.output.setPlainText(f"Process inventory unavailable: {e}\nInstall dependencies with: pip install -r requirements.txt")

    def export(self):
        lines = ["PID,PROCESS,USERNAME,MEMORY_MB"] + [",".join('"' + str(v).replace('"','""') + '"' for v in row) for row in getattr(self, "rows", [])]
        self.save_text("\n".join(lines), "edr-process-inventory.csv")
