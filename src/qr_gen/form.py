from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import QWidget

from qr_gen import STYLES, UI


def load(ui_loader: QUiLoader) -> QWidget:
    form = ui_loader.load(UI / "form.ui")
    with open(STYLES / "form.qss") as file:
        form.setStyleSheet(file.read())
    return form
