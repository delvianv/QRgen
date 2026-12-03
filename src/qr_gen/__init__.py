from importlib import resources

import qr_gen

DATA = resources.files(qr_gen) / "data"
STYLES = DATA / "styles"
UI = DATA / "ui"
