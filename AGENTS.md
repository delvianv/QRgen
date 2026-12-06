# AGENTS.md

## Repository state
- Git repo on `dev`; remote `git@github.com:delvianv/QRgen.git`. Active local development branch (may be ahead of remote).
- No dependency manifest, build/test/lint config, or CI are checked in. `.gitignore` ignores `.venv/`, `__pycache__/`, and `*.py[cod]`.
- Local `.venv/` exists (Python 3.14.10) with PySide6 and segno installed; dependencies are not declared in project files.

## Code layout
- `src/qr_gen/` - Python package.
  - `__init__.py` - package data paths via `importlib.resources`: `DATA = resources.files(qr_gen) / "data"`, `STYLES = DATA / "styles"`, `UI = DATA / "ui"`.
  - `__main__.py` - entrypoint: `from qr_gen import ui; ui.load()`.
  - `ui.py` - app bootstrap: creates `QUiLoader` and `QApplication`, loads the main window via `main.load(ui_loader)`, then `show()` and `exec()`.
  - `main.py` - `load(ui_loader)` loads `UI/main.ui`, initializes `window.qr_code = None`, disables Save/Print until a QR exists, inserts the form via `form.load(ui_loader)` into `window.formScrollArea`, connects `generate/clear/save/print` buttons to `qr` functions, applies `STYLES/main.qss`.
  - `form.py` - `load(ui_loader)` loads `UI/form.ui` and applies `STYLES/form.qss`.
  - `qr.py` - QR/form actions: `generate_qr(window)` reads form fields, builds a JSON payload, generates a QR with `segno`, shows it in `window.qrPreview`, and enables Save/Print; `clear_form(window)` resets form fields/preview, clears `window.qr_code`, and disables Save/Print; `save_qr`/`print_qr` are stubs.
  - `data/ui/main.ui` - main Qt Designer window loaded at runtime.
  - `data/ui/form.ui` - employee information form loaded at runtime into `main.ui`'s `formScrollArea`.
  - `data/styles/main.qss` - stylesheet for main window.
  - `data/styles/form.qss` - stylesheet for form widget.

## Commands
- Run app (GUI): `PYTHONPATH=src .venv/bin/python -m qr_gen` (`src/` layout; no packaging/install config checked in).
- Quick import check: `PYTHONPATH=src .venv/bin/python -c "import qr_gen"`.
- Quick syntax check: `PYTHONPATH=src .venv/bin/python -m py_compile src/qr_gen/*.py`.

## Gaps / verify before assuming
- PySide6 and segno are present in `.venv/` but not declared in project files; no checked-in dependency manifest.
- `save_qr` and `print_qr` are stubs; QR generation works but has no validation/default-date handling beyond current widget values.
- No tests, lint, format, typecheck, or CI configuration found.
- `ui.py`/loaders do minimal error handling; `QUiLoader.load()` failures and missing resources will surface as runtime errors.
- `src/qr_gen/__pycache__/` may contain stale `.pyc` files (e.g. old `qr`/`template` artifacts) not matching tracked sources; treat as stale.
- Treat files tracked by git as source; local `__pycache__/` artifacts may exist but are ignored.
