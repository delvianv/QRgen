# AGENTS.md

## Repository state
- Git repo on `dev`; remote `git@github.com:delvianv/QRgen.git`. Active local development branch (may be ahead of remote).
- `requirements.txt` pins PySide6/segno dependencies; no packaging, build, test, lint, or CI config is checked in. `.gitignore` ignores `.venv/`, `__pycache__/`, and `*.py[cod]`.
- Local `.venv/` exists (Python 3.14.10) with PySide6 and segno installed.

## Code layout
- `src/qr_gen/` - Python package.
  - `__init__.py` - package metadata/data paths via `importlib.resources`: `__version__`, `DATA = resources.files(qr_gen) / "data"`, `ICONS = DATA / "icons"`, `STYLES = DATA / "styles"`, `UI = DATA / "ui"`.
  - `__main__.py` - entrypoint: `from qr_gen import ui; ui.load()`.
  - `ui.py` - app bootstrap: creates `QUiLoader` and `QApplication`, sets app name/icon, loads the main window via `main.load(ui_loader)`, connects Help > About to `about.load(...)`, then `show()` and `exec()`.
  - `main.py` - `load(ui_loader)` loads `UI/main.ui`, initializes `window.qr_code = None`, disables Save until a QR exists, inserts the form via `form.load(ui_loader)` into `window.formScrollArea`, connects `generate/clear/save` buttons to `qr` functions, applies `STYLES/main.qss`.
  - `form.py` - `load(ui_loader)` loads `UI/form.ui` and applies `STYLES/form.qss`.
  - `about.py` - `load(ui_loader, window)` loads `UI/about.ui` as a dialog parented to the main window, sets icon/version labels, applies `STYLES/about.qss`, then `exec()`.
  - `qr.py` - QR/form actions: `generate_qr(window)` reads form fields, builds a JSON payload, generates a QR with `segno`, shows it in `window.qrPreview`, and enables Save; `clear_form(window)` resets form fields/preview, clears `window.qr_code`, and disables Save; `save_qr(window)` saves the current QR as an SVG file.
  - `data/ui/main.ui` - main Qt Designer window (`Medora`) with form/preview layout and Help > About action.
  - `data/ui/form.ui` - employee information form loaded at runtime into `main.ui`'s `formScrollArea`.
  - `data/ui/about.ui` - About dialog UI.
  - `data/styles/main.qss` - stylesheet for main window.
  - `data/styles/form.qss` - stylesheet for form widget.
  - `data/styles/about.qss` - stylesheet for About dialog.
  - `data/icons/icon.png` - app icon asset.

## Commands
- Run app (GUI): `PYTHONPATH=src .venv/bin/python -m qr_gen` (`src/` layout; no packaging/install config checked in).
- Quick import check: `PYTHONPATH=src .venv/bin/python -c "import qr_gen"`.
- Quick syntax check: `PYTHONPATH=src .venv/bin/python -m py_compile src/qr_gen/*.py`.

## Gaps / verify before assuming
- `requirements.txt` lists PySide6/segno (and transitive pins), but there is no packaging metadata (`pyproject.toml`/`setup.py`) or lockfile workflow beyond that.
- `save_qr` saves the current QR as SVG but has minimal filename/default handling and no save-error feedback; QR generation has no validation and mostly serializes current widget values as-is (employment date uses an explicit `Unspecified` sentinel).
- No tests, lint, format, typecheck, or CI configuration found.
- `ui.py`/loaders do minimal error handling; `QUiLoader.load()` failures and missing resources will surface as runtime errors.
- `src/qr_gen/__pycache__/` may contain stale `.pyc` files (e.g. old `qr`/`template` artifacts) not matching tracked sources; treat as stale.
- Treat files tracked by git as source; local `__pycache__/` artifacts may exist but are ignored.
