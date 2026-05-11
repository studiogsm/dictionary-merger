# Changelog

All notable changes to **Dictionary Merger** are documented in this file.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [1.0.0] - 2025

Initial public release.

### Added
- Bilingual GUI (English default, Polish switchable from the **Language** menu).
- Language preference persisted in `~/.dictionary_merger_config.json`.
- File list with **Add files**, **Remove selected**, **Clear**, **Move up**, **Move down**.
- Optional drag-and-drop input via `tkinterdnd2` (graceful fallback to the file picker when the library is missing).
- Output folder picker and custom output file name (auto-appends `.txt` if omitted).
- Binary-safe merge that preserves original file encoding.
- Newline guard between files - inserts `\n` only when the preceding file did not end with one, preventing line collisions.
- Per-file progress bar, line and size counters in the final report.
- About dialog with full author / laboratory attribution.
- `build_v1_0_0.bat` for one-click PyInstaller build to a standalone EXE.
- `--collect-all tkinterdnd2` flag in the build script so drag-and-drop works inside the packaged EXE.

### Notes
- Tested on Windows 10 / 11 with Python 3.10 and 3.12.
- No external runtime dependencies beyond the standard library, except optional `tkinterdnd2`.
