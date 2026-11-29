import hashlib, json, os, datetime
from pathlib import Path
from PySide6.QtWidgets import QPushButton, QLineEdit, QTextEdit, QFileDialog, QHBoxLayout
from .common import ToolPage, section_label

class ForensicsWidget(ToolPage):
    def __init__(self):
        super().__init__("MR.DOTEXE FORENSICS", "Create a local file evidence record with SHA-256, size, timestamps, and a JSON manifest.")
        self.layout.addWidget(section_label("EVIDENCE FILE"))
        row = QHBoxLayout()
        self.path = QLineEdit()
        self.path.setPlaceholderText("Choose a file to examine...")
        browse = QPushButton("BROWSE")
        browse.clicked.connect(self.browse)
        row.addWidget(self.path, 1); row.addWidget(browse)
        self.layout.addLayout(row)
        run = QPushButton("GENERATE EVIDENCE RECORD")
        run.setObjectName("Primary")
        run.clicked.connect(self.inspect)
        self.layout.addWidget(run)
        self.output = QTextEdit()
        self.output.setReadOnly(True)
        self.layout.addWidget(self.output, 1)
        self.add_export_button(self.export, "EXPORT JSON MANIFEST")

    def browse(self):
        path, _ = QFileDialog.getOpenFileName(self, "Select evidence file")
        if path: self.path.setText(path)

    def inspect(self):
        p = Path(self.path.text().strip())
        if not p.is_file():
            self.output.setPlainText("Select an existing file first.")
            return
        h = hashlib.sha256()
        with p.open("rb") as f:
            for chunk in iter(lambda: f.read(1024 * 1024), b""):
                h.update(chunk)
        st = p.stat()
        self.record = {
            "tool": "MR.DOTEXE FORENSICS",
            "file_name": p.name,
            "absolute_path": str(p.resolve()),
            "size_bytes": st.st_size,
            "sha256": h.hexdigest(),
            "modified_utc": datetime.datetime.fromtimestamp(st.st_mtime, datetime.timezone.utc).isoformat(),
            "collected_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "note": "Hash and metadata record only; chain of custody must be maintained separately."
        }
        self.output.setPlainText(json.dumps(self.record, indent=2))
    def export(self):
        if hasattr(self, "record"):
            self.save_text(json.dumps(self.record, indent=2), "evidence-manifest.json")
        else:
            self.output.setPlainText("Generate an evidence record before exporting.")
