from importlib import resources

import qr_gen

__version__ = "1.0.0"

DATA = resources.files(qr_gen) / "data"
ICONS = DATA / "icons"
STYLES = DATA / "styles"
UI = DATA / "ui"
