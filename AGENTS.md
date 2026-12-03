# AGENTS.md

## Repository state
- Git repo on `dev`; remote `git@github.com:delvianv/QRgen.git`. Two commits on branch; working tree is dirty.
- Local modifications: `AGENTS.md`, `src/qr_gen/__init__.py`, `src/qr_gen/__main__.py`, `src/qr_gen/data/ui/main.ui`, `src/qr_gen/ui.py`.
- Untracked: `src/qr_gen/data/styles/` (`form.qss`, `main.qss`), `src/qr_gen/data/ui/form.ui`, `src/qr_gen/form.py`, `src/qr_gen/main.py`.
- No dependency manifest, build/test/lint config, or CI are checked in. `.gitignore` ignores `.venv/`, `__pycache__/`, and `*.py[cod]`.
- Local `.venv/` exists (Python 3.14.10) and includes PySide6 tooling; it is not declared in project files.

## Code layout
- `src/qr_gen/` - Python package.
  - `__init__.py` - package data paths via `importlib.resources`: `DATA = resources.files(qr_gen) / "data"`, `STYLES = DATA / "styles"`, `UI = DATA / "ui"`.
  - `__main__.py` - entrypoint: `from qr_gen import ui; ui.load()`.
  - `ui.py` - app bootstrap: creates `QUiLoader` and `QApplication`, loads main window via `main.load(ui_loader)`, loads form via `form.load(ui_loader)`, sets form into `window.formScrollArea`, then `show()` and `exec()`.
  - `main.py` - `load(ui_loader)` loads `UI/main.ui` and applies `STYLES/main.qss`.
  - `form.py` - `load(ui_loader)` loads `UI/form.ui` and applies `STYLES/form.qss`.
  - `data/ui/main.ui` - main Qt Designer window loaded at runtime.
  - `data/ui/form.ui` - employee information form loaded at runtime into `main.ui`'s `formScrollArea`.
  - `data/styles/main.qss` - stylesheet for main window.
  - `data/styles/form.qss` - stylesheet for form widget.

## Commands
- Run app (GUI): `PYTHONPATH=src .venv/bin/python -m qr_gen` (`src/` layout; no packaging/install config checked in).
- Quick import check: `PYTHONPATH=src .venv/bin/python -c "import qr_gen"`.

## Gaps / verify before assuming
- PySide6 is present in `.venv/` but not declared in project files; no checked-in dependency manifest.
- No tests, lint, format, typecheck, or CI configuration found.
- `ui.py`/loaders currently do minimal error handling; `QUiLoader.load()` failures and missing resources will surface as runtime errors.
- `src/qr_gen/__pycache__/` contains stale `qr.cpython-314.pyc` and `template.cpython-314.pyc` with no corresponding source files in the working tree; treat as stale/unknown unless restored.
- Treat files tracked by git as source; local `__pycache__/` artifacts may exist but are ignored.
