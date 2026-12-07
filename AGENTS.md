# AGENTS.md

## Repository state
- Git repo on `main`; remote `git@github.com:delvianv/QRgen.git` (tracks `origin/main`).
- `requirements.txt` pins PySide6/segno dependencies (including PySide6 extras and shiboken6); no packaging, build, test, lint, README, or CI config is checked in. `.gitignore` currently ignores `.venv/` and `__pycache__/`.
- Local `.venv/` exists (Python 3.14.10) with PySide6 and segno installed.

## Code layout
- `src/qr_gen/` - Python package (run as `python -m qr_gen`).
  - `__init__.py` - package metadata/data paths via `importlib.resources`: `__version__` (`1.0.0`), `DATA = resources.files(qr_gen) / "data"`, `ICONS = DATA / "icons"`, `STYLES = DATA / "styles"`, `UI = DATA / "ui"`.
  - `__main__.py` - entrypoint: `from qr_gen import ui; ui.load()`.
  - `ui.py` - app bootstrap: creates `QUiLoader` and `QApplication`, sets app name/icon (`Medora`, `data/icons/icon.png`), loads the main window via `main.load(ui_loader)`, connects Help > About to `about.load(...)`, then `show()` and `exec()`.
  - `main.py` - `load(ui_loader)` loads `UI/main.ui`, initializes `window.qr_code = None`, inserts the form via `form.load(ui_loader)` into `window.formScrollArea`, connects `generate/clear/save` buttons to `qr` functions, applies `STYLES/main.qss`.
  - `form.py` - `load(ui_loader)` loads `UI/form.ui` and applies `STYLES/form.qss`.
  - `about.py` - `load(ui_loader, window)` loads `UI/about.ui` as a modal dialog parented to the main window, sets icon/version labels, applies `STYLES/about.qss`, then `exec()`.
  - `qr.py` - QR/form actions:
    - `generate_qr(window)` reads form fields by widget name, builds a JSON payload (`ensure_ascii=False`), generates a QR with `segno`, renders a PNG preview into `window.qrPreview` (scaled to label size), stores `window.qr_code`, and enables Save.
    - `clear_form(window)` clears all `QLineEdit` fields, resets blood group to index 0, resets employment date to its minimum-date sentinel (`Unspecified` in payload), restores preview text, clears `window.qr_code`, and disables Save.
    - `save_qr(window)` prompts with `QFileDialog.getSaveFileName` (default `<first> <last>.svg`, SVG filter) and saves the current QR as SVG via `segno`.
  - `data/ui/main.ui` - main Qt Designer window (`Medora`) with form/preview layout, Save disabled by default, and Help > About action (`actionAbout`).
  - `data/ui/form.ui` - employee information form loaded at runtime into `main.ui`'s `formScrollArea`; widget object names are the code contract used by `qr.py`.
  - `data/ui/about.ui` - About dialog UI (`iconLabel`, `versionLabel`, etc.).
  - `data/styles/main.qss` - stylesheet for main window.
  - `data/styles/form.qss` - stylesheet for form widget.
  - `data/styles/about.qss` - stylesheet for About dialog.
  - `data/icons/icon.png` - app icon asset.

## Commands
- Run app (GUI): `PYTHONPATH=src .venv/bin/python -m qr_gen` (`src/` layout; no packaging/install config checked in).
- Quick import check: `PYTHONPATH=src .venv/bin/python -c "import qr_gen"`.
- Quick syntax check: `PYTHONPATH=src .venv/bin/python -m py_compile src/qr_gen/*.py`.

## Gaps / verify before assuming
- `requirements.txt` lists PySide6/segno (and transitive pins), but there is no packaging metadata (`pyproject.toml`/`setup.py`) or lockfile workflow beyond that; runtime resource loading assumes package data is available at `qr_gen/data`.
- `save_qr` saves the current QR as SVG but has minimal filename/default handling and no save-error feedback; QR generation has no input validation and mostly serializes current widget values as-is (employment date uses an explicit `Unspecified` sentinel when left at minimum).
- QR preview is scaled when generated but not re-scaled on window resize; no persistence/config beyond the generated in-memory QR object.
- No tests, lint, format, typecheck, or CI configuration found.
- `ui.py`/loaders do minimal error handling; `QUiLoader.load()` failures and missing resources will surface as runtime errors.
- Local `src/qr_gen/__pycache__/` may contain stale `.pyc` files not matching tracked sources; treat as stale.
- Treat files tracked by git as source; local `__pycache__/` artifacts may exist but are ignored.
