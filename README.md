<p align="center">
  <img src="https://img.shields.io/badge/version-1.0.0-blue?style=for-the-badge" />
  <img src="https://img.shields.io/badge/python-3.10+-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/platform-Windows-lightgrey?style=for-the-badge" />
  <img src="https://img.shields.io/badge/license-Forensic%20Use%20Only-red?style=for-the-badge" />
</p>

<h1 align="center">Dictionary Merger</h1>

<p align="center">
  Simple GUI tool for merging multiple <code>.txt</code> wordlist / dictionary files into one combined wordlist.<br>
  Designed for digital forensics workflows: password recovery, bruteforce attacks, expert opinion preparation.
</p>

---

## Author

**Krystian Zarzecki**
President of the Board - Wezafon Sp. z o.o. (brand: **Laboratorium Elektroniki**)
Court-Appointed Expert in Digital Forensics & Teleinformatics
District Court in Tarnobrzeg, Poland

- Web: [laboratorium-elektroniki.pl](https://laboratorium-elektroniki.pl)
- Facebook: [facebook.com/LaboratoriumElektroniki](https://facebook.com/LaboratoriumElektroniki)
- GitHub: [github.com/studiogsm](https://github.com/studiogsm)

---

## Features

| Feature | Description |
|---|---|
| **Drag and drop** | Drop multiple `.txt` files directly onto the list. |
| **Manual add** | Standard file picker as a fallback. |
| **Reorder** | Move selected files up or down to control merge order. |
| **Custom output** | Choose output folder and file name. |
| **Binary-safe merge** | Files are merged in binary mode - preserves the original encoding (UTF-8, CP1250, etc.). |
| **Newline guard** | Automatically inserts `\n` between files if the previous file did not end with one. Prevents the last word of file A being glued to the first word of file B. |
| **Progress bar** | Per-file progress, line and size counters in the final report. |
| **Language switch** | UI in **English** (default) or **Polish**. Setting is persisted between runs. |
| **Standalone EXE** | One-click build to a single `.exe` file with PyInstaller. |

---

## Requirements

- **Python 3.10+**
- `tkinter` - included with standard Python on Windows
- `tkinterdnd2` - optional, enables drag and drop (`pip install tkinterdnd2`)
- `pyinstaller` - only for compiling to EXE

---

## Build (compile to Windows EXE)

Place both files in one folder and run:

```
build_v1_0_0.bat
```

The script installs PyInstaller and tkinterdnd2 automatically if missing.
Output: `dist\DictionaryMerger_v1_0_0.exe`

Manual build:

```
pip install tkinterdnd2 pyinstaller
pyinstaller --onefile --windowed --name "DictionaryMerger_v1_0_0" --collect-all tkinterdnd2 dictionary_merger_v1_0_0.py
```

The `--collect-all tkinterdnd2` flag is required - without it, drag and drop will silently fail inside the packaged EXE.

---

## Usage

1. Launch `DictionaryMerger_v1_0_0.exe` (or run `python dictionary_merger_v1_0_0.py`).
2. Add `.txt` files - drag and drop, or use **Add files**.
3. Optionally reorder them (Move up / Move down).
4. Pick output folder and file name.
5. Click **MERGE FILES**.

Switch language from **Language - English / Polski** menu. The choice is saved to `~/.dictionary_merger_config.json`.

---

## Version History

| Version | Release | Notes |
|---|---|---|
| **v1.0.0** | 2025 | Initial public release. EN/PL UI, drag and drop, binary-safe merge with newline guard, progress reporting, PyInstaller build script. |

---

## Legal Notice

This tool is intended for use by **authorized forensic examiners and law enforcement only**.
All analysis must be performed on legally obtained data in accordance with applicable laws and regulations.
The author assumes no responsibility for misuse.

---

## License

(c) 2025 Krystian Zarzecki / Laboratorium Elektroniki
All rights reserved. For authorized forensic use only.
