from PySide6.QtWidgets import QTextEdit, QPushButton, QHBoxLayout, QComboBox, QLabel
from .common import ToolPage, section_label

RULES = {
    "failed_login": ("HIGH", ["failed password", "authentication failure", "login failed"]),
    "privilege_change": ("MEDIUM", ["sudo", "privilege", "administrator"]),
    "service_change": ("MEDIUM", ["service installed", "new service", "scheduled task"]),
    "malware_signal": ("HIGH", ["quarantined", "malware", "suspicious file"]),
}

class SentinelWidget(ToolPage):
    def __init__(self):
        super().__init__("MR.DOTEXE SENTINEL", "Local log triage engine. Paste or load logs; matching is rule-based and transparent.")
        self.layout.addWidget(section_label("LOG INPUT"))
        self.input = QTextEdit()
        self.input.setPlaceholderText("Paste event logs here, one event per line...")
        self.input.setMinimumHeight(240)
        self.layout.addWidget(self.input)
        row = QHBoxLayout()
        self.filter = QComboBox()
        self.filter.addItems(["ALL SEVERITIES", "HIGH", "MEDIUM", "LOW"])
        run = QPushButton("ANALYZE LOGS")
        run.setObjectName("Primary")
        run.clicked.connect(self.analyze)
        row.addWidget(QLabel("FILTER"))
        row.addWidget(self.filter)
        row.addWidget(run)
        self.layout.addLayout(row)
        self.layout.addWidget(section_label("DETECTION OUTPUT"))
        self.output = QTextEdit()
        self.output.setReadOnly(True)
        self.output.setMinimumHeight(220)
        self.layout.addWidget(self.output)
        self.add_export_button(lambda: self.save_text(self.output.toPlainText(), "sentinel-report.txt"))

    def analyze(self):
        lines = self.input.toPlainText().splitlines()
        findings = []
        for number, line in enumerate(lines, 1):
            lower = line.lower()
            for rule, (severity, needles) in RULES.items():
                if any(n in lower for n in needles):
                    if self.filter.currentText() not in ("ALL SEVERITIES", severity):
                        continue
                    findings.append(f"[{severity}] line {number} | {rule} | {line}")
        if not findings:
            self.output.setPlainText(f"Analysis complete. {len(lines)} lines inspected.\nNo configured rule matched. This does not prove the log is benign.")
        else:
            self.output.setPlainText(f"Analysis complete. {len(lines)} lines inspected. {len(findings)} match(es).\n\n" + "\n".join(findings))
