from importlib import resources

from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import QApplication

import qr_gen

DATA = resources.files(qr_gen) / "data"
UI = DATA / "ui"


def main():
    ui_loader = QUiLoader()
    app = QApplication()
    window = ui_loader.load(UI / "main.ui")
    window.show()
    app.exec()
