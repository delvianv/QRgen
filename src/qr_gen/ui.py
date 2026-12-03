from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import QApplication, QWidget

from qr_gen import STYLES, form, main


def load():
    ui_loader = QUiLoader()
    app = QApplication()
    window: QWidget = main.load(ui_loader)
    window.formScrollArea.setWidget(form.load(ui_loader))
    window.show()
    app.exec()
