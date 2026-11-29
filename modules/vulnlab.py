from urllib.parse import urlparse
from PySide6.QtWidgets import QLineEdit, QPushButton, QTextEdit, QHBoxLayout, QLabel
from PySide6.QtCore import QThread, Signal
from .common import ToolPage, section_label

class HeaderWorker(QThread):
    done = Signal(str)
    def __init__(self, url): super().__init__(); self.url = url
    def run(self):
        try:
            import requests
            r = requests.get(self.url, timeout=8, allow_redirects=True, headers={"User-Agent":"MrDotExe-VulnLab/1.0"})
            headers = {k.lower(): v for k,v in r.headers.items()}
            checks = [
                ("Strict-Transport-Security", "strict-transport-security", "HIGH", "Enforce HTTPS on supported sites."),
                ("Content-Security-Policy", "content-security-policy", "MEDIUM", "Reduce script and content injection exposure."),
                ("X-Content-Type-Options", "x-content-type-options", "LOW", "Set nosniff."),
                ("X-Frame-Options", "x-frame-options", "MEDIUM", "Control framing; CSP frame-ancestors is the modern alternative."),
                ("Referrer-Policy", "referrer-policy", "LOW", "Set an explicit referrer policy."),
                ("Permissions-Policy", "permissions-policy", "LOW", "Restrict browser features not required by the site."),
            ]
            out = [f"URL: {r.url}", f"HTTP STATUS: {r.status_code}", "", "SECURITY HEADER REVIEW"]
            for label, key, severity, remediation in checks:
                if key in headers: out.append(f"[PRESENT] {label}: {headers[key]}")
                else: out.append(f"[MISSING / {severity}] {label} — {remediation}")
            out += ["", "This is a limited header review, not a penetration test or proof of security."]
            self.done.emit("\n".join(out))
        except Exception as e: self.done.emit(f"Request failed: {e}")

class VulnLabWidget(ToolPage):
    def __init__(self):
        super().__init__("MR.DOTEXE VULNLAB", "Passive HTTP security-header review for a site you own or are explicitly authorized to assess.")
        self.layout.addWidget(section_label("AUTHORIZED TARGET URL"))
        row = QHBoxLayout()
        self.url = QLineEdit(); self.url.setPlaceholderText("https://example.com")
        run = QPushButton("CHECK HEADERS"); run.setObjectName("Primary"); run.clicked.connect(self.check)
        row.addWidget(self.url, 1); row.addWidget(run); self.layout.addLayout(row)
        self.output = QTextEdit(); self.output.setReadOnly(True); self.layout.addWidget(self.output, 1)
        self.add_export_button(lambda: self.save_text(self.output.toPlainText(), "vulnlab-report.txt"))

    def check(self):
        value = self.url.text().strip()
        parsed = urlparse(value)
        if parsed.scheme not in ("http", "https") or not parsed.netloc:
            self.output.setPlainText("Enter a valid http:// or https:// URL.")
            return
        self.output.setPlainText("Checking response headers...")
        self.worker = HeaderWorker(value)
        self.worker.done.connect(self.output.setPlainText)
        self.worker.start()
