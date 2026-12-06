from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import QMainWindow

from qr_gen import ICONS, STYLES, UI, __version__


def load(ui_loader: QUiLoader, window: QMainWindow):
    dialog = ui_loader.load(UI / "about.ui", window)
    icon_pixmap = QPixmap(ICONS / "icon.svg").scaledToHeight(
        128, Qt.SmoothTransformation
    )
    dialog.iconLabel.setPixmap(icon_pixmap)
    dialog.versionLabel.setText(__version__)
    with open(STYLES / "about.qss") as file:
        dialog.setStyleSheet(file.read())
    dialog.exec()
