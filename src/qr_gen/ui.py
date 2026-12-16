from PySide6.QtGui import QIcon
from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import QApplication, QMainWindow

from qr_gen import ICONS, about, main


def load():
    ui_loader = QUiLoader()
    app = QApplication()
    app.setApplicationName("Medora")
    app.setWindowIcon(QIcon(f"{ICONS}/icon.png"))
    window: QMainWindow = main.load(ui_loader)
    window.aboutAction.triggered.connect(lambda: about.load(ui_loader, window))
    window.show()
    app.exec()
