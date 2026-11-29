import platform, os, shutil, subprocess, datetime
from PySide6.QtWidgets import QPushButton, QTextEdit
from .common import ToolPage, section_label

class BaselineWidget(ToolPage):
    def __init__(self):
        super().__init__("MR.DOTEXE BASELINE", "Local workstation security hygiene checks. Findings are informational and may require administrator review.")
        self.layout.addWidget(section_label("WORKSTATION BASELINE"))
        run = QPushButton("RUN LOCAL AUDIT"); run.setObjectName("Primary"); run.clicked.connect(self.audit)
        self.layout.addWidget(run)
        self.output = QTextEdit(); self.output.setReadOnly(True); self.layout.addWidget(self.output, 1)
        self.add_export_button(lambda: self.save_text(self.output.toPlainText(), "baseline-audit.txt"))

    def audit(self):
        findings = [
            "MR.DOTEXE BASELINE AUDIT",
            f"Timestamp: {datetime.datetime.now().astimezone().isoformat()}",
            f"Platform: {platform.platform()}",
            f"Python: {platform.python_version()}",
            f"Current user: {os.environ.get('USERNAME') or os.environ.get('USER') or 'unknown'}",
            "",
            "CHECKS"
        ]
        findings.append(f"[INFO] System drive free space: {round(shutil.disk_usage(os.path.abspath(os.sep)).free / (1024**3), 2)} GB")
        if platform.system() == "Windows":
            findings.append("[INFO] Windows Defender and Firewall status are not queried by this portable baseline build.")
            findings.append("[RECOMMENDATION] Verify Microsoft Defender real-time protection and Windows Firewall in Windows Security.")
            findings.append("[RECOMMENDATION] Apply Windows Update and review local administrator memberships.")
        elif platform.system() == "Darwin":
            findings.append("[RECOMMENDATION] Verify FileVault, firewall, Gatekeeper, and macOS updates.")
        else:
            findings.append("[RECOMMENDATION] Verify host firewall, disk encryption, automatic updates, and least-privilege accounts.")
        findings += ["", "Limitations: this is a lightweight checklist, not a compliance certification or full configuration audit."]
        self.output.setPlainText("\n".join(findings))
