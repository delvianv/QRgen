from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import QApplication, QMainWindow

from qr_gen import about, main


def load():
    ui_loader = QUiLoader()
    app = QApplication()
    window: QMainWindow = main.load(ui_loader)
    window.actionAbout.triggered.connect(lambda: about.load(ui_loader, window))
    window.show()
    app.exec()
