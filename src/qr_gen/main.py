from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import QWidget

from qr_gen import STYLES, UI, form, qr


def load(ui_loader: QUiLoader) -> QWidget:
    window = ui_loader.load(UI / "main.ui")
    window.qr_code = None
    window.formScrollArea.setWidget(form.load(ui_loader))
    window.generateButton.clicked.connect(lambda: qr.generate_qr(window))
    window.clearButton.clicked.connect(lambda: qr.clear_form(window))
    window.saveButton.clicked.connect(lambda: qr.save_qr(window))
    window.printButton.clicked.connect(lambda: qr.print_qr(window))
    with open(STYLES / "main.qss") as file:
        window.setStyleSheet(file.read())
    return window
