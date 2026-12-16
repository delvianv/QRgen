# AGENTS.md

## Project
- Small PySide6 desktop app (`Medora`) packaged as `src/qr_gen`.
- No automated tests, lint, typecheck, or CI config are present in this repo.

## Run / build
- Python venv: `.venv/` (repo-local). Dependencies: `requirements.txt`.
- Run locally (verified): `PYTHONPATH=src .venv/bin/python -m qr_gen`
- Build Windows-style one-file app via PyInstaller spec: `pyinstaller Medora.spec`
  - Spec entrypoint: `src/qr_gen/__main__.py`; bundles `src/qr_gen/data` and icon `src/qr_gen/data/icons/icon.ico`.

## Code map (runtime wiring)
- `src/qr_gen/__main__.py` -> `ui.load()` (`src/qr_gen/ui.py`).
- `ui.load()` creates `QUiLoader`/`QApplication`, loads `main.ui`, wires actions/buttons to handlers, then shows the window.
- `main.load()` (`main.py`) loads `main.ui`, injects the form widget (`form.load()` loads `form.ui`), and connects generate/clear/save.
- `qr.py` owns form read/clear, QR generation, and save. `about.py` loads `about.ui` as a modal dialog.
- `__init__.py` defines `__version__` and `DATA/ICONS/STYLES/UI` paths via `importlib.resources`.

## UI / data gotchas
- Qt Designer `.ui` files are loaded at runtime with `QUiLoader` (not compiled). Widget/object names in `src/qr_gen/data/ui/*.ui` are the Python API (`window.generateQRbutton`, `form.drivingLicenceEdit`, etc.); renaming in `.ui` requires matching Python updates.
- QSS lives in `src/qr_gen/data/styles/*.qss` and is applied per-widget/window at load time; stylesheet selectors depend on object names.
- QR content is JSON built in `src/qr_gen/qr.py`; changing field labels/keys changes encoded QR payload (compatibility impact).
- Static assets/data must remain under `src/qr_gen/data/` to be found by `importlib.resources` and the PyInstaller spec.
