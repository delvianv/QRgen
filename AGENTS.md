# AGENTS.md

## Repository state
- Fresh git repo on `main` with no commits; remote `git@github.com:delvianv/QRgen.git`.
- No dependency manifest, build/test/lint config, or CI are checked in yet. `.gitignore` ignores only `.venv/`.
- Local `.venv/` exists (Python 3.14.10) and includes PySide6 tooling.

## Code layout
- `src/qr_gen/` - Python package.
  - `__main__.py` - entrypoint: `from qr_gen import ui; ui.main()`.
  - `ui.py` - loads Qt UI via `PySide6.QtUiTools.QUiLoader` and `importlib.resources`; main window comes from `src/qr_gen/data/ui/main.ui`.
  - `data/ui/main.ui` - Qt Designer UI file loaded at runtime as package data.

## Commands
- Run app (GUI): `PYTHONPATH=src .venv/bin/python -m qr_gen` (no packaging/install config; `PYTHONPATH=src` needed for current `src/` layout).
- Quick import check: `PYTHONPATH=src .venv/bin/python -c "import qr_gen"`.

## Gaps / verify before assuming
- No checked-in dependency manifest; PySide6 is present in `.venv/` but not declared in project files.
- No tests, lint, format, typecheck, or CI configuration found.
