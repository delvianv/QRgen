from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import QWidget

from qr_gen import STYLES, UI


def load(ui_loader: QUiLoader) -> QWidget:
    window = ui_loader.load(UI / "main.ui")
    with open(STYLES / "main.qss") as file:
        window.setStyleSheet(file.read())
    return window
