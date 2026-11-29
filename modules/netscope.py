import struct, os
from PySide6.QtWidgets import QPushButton, QLineEdit, QTextEdit, QFileDialog, QHBoxLayout
from .common import ToolPage, section_label

class NetScopeWidget(ToolPage):
    def __init__(self):
        super().__init__("MR.DOTEXE NETSCOPE", "Offline PCAP metadata inspection. This module reads a capture file; it does not sniff or transmit traffic.")
        self.layout.addWidget(section_label("PCAP FILE"))
        row = QHBoxLayout()
        self.path = QLineEdit(); self.path.setPlaceholderText("Select .pcap file...")
        browse = QPushButton("BROWSE"); browse.clicked.connect(self.browse)
        row.addWidget(self.path, 1); row.addWidget(browse); self.layout.addLayout(row)
        run = QPushButton("INSPECT CAPTURE"); run.setObjectName("Primary"); run.clicked.connect(self.inspect)
        self.layout.addWidget(run)
        self.output = QTextEdit(); self.output.setReadOnly(True); self.layout.addWidget(self.output, 1)
        self.add_export_button(lambda: self.save_text(self.output.toPlainText(), "netscope-report.txt"))

    def browse(self):
        p, _ = QFileDialog.getOpenFileName(self, "Select PCAP", "", "PCAP files (*.pcap);;All files (*)")
        if p: self.path.setText(p)

    def inspect(self):
        p = self.path.text().strip()
        if not os.path.isfile(p):
            self.output.setPlainText("Select an existing classic PCAP file.")
            return
        try:
            with open(p, "rb") as f:
                header = f.read(24)
                if len(header) != 24: raise ValueError("File is too small for a PCAP global header.")
                magic = header[:4]
                formats = {
                    b"\xd4\xc3\xb2\xa1": ("<", "microseconds"),
                    b"\xa1\xb2\xc3\xd4": (">", "microseconds"),
                    b"\x4d\x3c\xb2\xa1": ("<", "nanoseconds"),
                    b"\xa1\xb2\x3c\x4d": (">", "nanoseconds"),
                }
                if magic not in formats: raise ValueError("Unsupported PCAP format or invalid magic bytes. PCAPNG is not supported in this build.")
                endian, precision = formats[magic]
                _, major, minor, _, _, snaplen, network = struct.unpack(endian + "IHHIIII", header)
                count = 0
                while True:
                    ph = f.read(16)
                    if not ph: break
                    if len(ph) != 16: raise ValueError("Truncated packet header.")
                    sec, frac, incl, orig = struct.unpack(endian + "IIII", ph)
                    if incl > snaplen or incl > 64 * 1024 * 1024: raise ValueError("Invalid packet length; stopping to avoid malformed capture.")
                    payload = f.read(incl)
                    if len(payload) != incl: raise ValueError("Truncated packet data.")
                    count += 1
            self.output.setPlainText(
                f"FILE: {os.path.basename(p)}\nPCAP VERSION: {major}.{minor}\nTIMESTAMP PRECISION: {precision}\n"
                f"SNAPLEN: {snaplen}\nLINK TYPE: {network}\nPACKET RECORDS: {count}\n\n"
                "Scope: metadata only. No packet payload decoding, network probing, or traffic transmission."
            )
        except Exception as e:
            self.output.setPlainText(f"PCAP inspection failed: {e}")
