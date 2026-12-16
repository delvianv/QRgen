from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import QMainWindow

from qr_gen import STYLES, UI, form, qr


def load(ui_loader: QUiLoader) -> QMainWindow:
    window = ui_loader.load(UI / "main.ui")
    window.qr_code = None
    window.formScrollArea.setWidget(form.load(ui_loader))
    window.generateQRbutton.clicked.connect(lambda: qr.generate_qr(window))
    window.clearFormButton.clicked.connect(lambda: qr.clear_form(window))
    window.saveQRbutton.clicked.connect(lambda: qr.save_qr(window))
    window.setStyleSheet((STYLES / "main.qss").read_text())
    return window
