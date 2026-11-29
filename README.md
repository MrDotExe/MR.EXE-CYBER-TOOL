# MR.DOTEXE // CYBER SUITE

A modular, dark red/black desktop security workbench built with Python and PySide6.

**Profile / watermark:** [github.com/MrDotExe](https://github.com/MrDotExe)

## Included modules

1. **Sentinel** — local log triage with transparent keyword rules.
2. **Forensics** — SHA-256 hashing and evidence metadata manifest.
3. **NetScope** — offline classic-PCAP global-header and packet-record inspection.
4. **VulnLab** — passive HTTP security-header review for authorized targets.
5. **EDR-Lite** — read-only local process inventory.
6. **Baseline** — lightweight local workstation hygiene checklist.

The original BinaryLab/reverse-engineering idea has deliberately been replaced with Baseline, as requested.

## Requirements

- Python 3.10+
- Windows 10/11, Linux, or macOS
- Internet access is needed only for VulnLab's HTTP request.

## Run on Windows

```powershell
py -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python main.py
```

## Run on Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python main.py
```

## Build a Windows executable

```powershell
pip install pyinstaller
pyinstaller --noconfirm --clean --windowed --name MrDotExe-Cyber-Suite --collect-all PySide6 main.py
```

The executable will be in `dist/`.

## Project structure

```text
MrDotExe_Cyber_Suite/
├── main.py
├── requirements.txt
├── README.md
├── LICENSE
└── modules/
    ├── __init__.py
    ├── common.py
    ├── sentinel.py
    ├── forensics.py
    ├── netscope.py
    ├── vulnlab.py
    ├── edr_lite.py
    └── baseline.py
```

## Safety and scope

- The suite is intended for defensive analysis and systems you own or are authorized to assess.
- No stealth, persistence, credential theft, exploit automation, process injection, anti-cheat bypass, or malware behavior is included.
- NetScope reads offline classic PCAP files only; PCAPNG and deep protocol dissection are not included in this initial release.
- VulnLab performs a single ordinary HTTP GET to inspect response headers. It is not a vulnerability scanner or penetration test.
- EDR-Lite is a read-only process inventory, not a kernel EDR.
- Baseline is an informational checklist, not a compliance certification.

## Verification

The source files are included separately. Install the dependencies and run `python main.py` to validate the GUI in your environment. This package has not been represented as tested on your specific Windows machine.

---
i will update project 
**MR.DOTEXE // CYBER SUITE**  
Built for [MrDotExe](https://github.com/MrDotExe)
