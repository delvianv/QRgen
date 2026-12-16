import io
import json

import segno
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QFileDialog, QLineEdit, QWidget


def _employment_date(form: QWidget) -> str:
    if form.employmentDateEdit.date() == form.employmentDateEdit.minimumDate():
        return "Unspecified"
    return form.employmentDateEdit.date().toString("yyyy/MM/dd")


def clear_form(window: QWidget):
    form = window.formScrollArea.widget()
    for edit in form.findChildren(QLineEdit):
        edit.clear()
    form.bloodGroupComboBox.setCurrentIndex(0)
    form.employmentDateEdit.setDate(form.employmentDateEdit.minimumDate())
    window.qrLabel.setText("Complete the form and click\nGenerate QR Code")
    window.qr_code = None
    window.saveQRbutton.setEnabled(False)


def generate_qr(window: QWidget):
    form = window.formScrollArea.widget()
    employee_info = {
        "First name": form.firstNameEdit.text(),
        "Last name": form.lastNameEdit.text(),
        "Nickname": form.nicknameEdit.text(),
        "Primary language": form.primaryLanguageEdit.text(),
        "Secondary language": form.secondaryLanguageEdit.text(),
        "ID number": form.idNumberEdit.text(),
        "Nationality": form.nationalityEdit.text(),
        "Address": form.addressEdit.text(),
        "Phone number": form.phoneNumberEdit.text(),
        "Next of kin": form.nextOfKinEdit.text(),
        "Next of kin phone number": form.nextOfKinPhoneNumberEdit.text(),
        "Medical aid": form.medicalAidEdit.text(),
        "Medical aid number": form.medicalAidNumberEdit.text(),
        "Blood group": form.bloodGroupComboBox.currentText(),
        "Medical devices": form.medicalDevicesEdit.text(),
        "Allergies": form.allergiesEdit.text(),
        "Chronic illness": form.chronicIllnessEdit.text(),
        "Chronic medicine": form.chronicMedicineEdit.text(),
        "Employment date": _employment_date(form),
        "Supervisor": form.supervisorEdit.text(),
        "Supervisor phone number": form.supervisorPhoneNumberEdit.text(),
        "Driving licence": form.drivingLicenceEdit.text(),
        "Access": form.accessEdit.text(),
        "Qualifications": form.qualificationsEdit.text(),
    }
    window.qr_code = segno.make(json.dumps(employee_info, ensure_ascii=False))

    qr_bytes = io.BytesIO()
    window.qr_code.save(qr_bytes, kind="png", scale=10)

    qr_pixmap = QPixmap()
    qr_pixmap.loadFromData(qr_bytes.getvalue())
    window.qrLabel.setPixmap(
        qr_pixmap.scaled(
            window.qrLabel.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation
        )
    )

    window.saveQRbutton.setEnabled(True)


def save_qr(window: QWidget):
    form = window.formScrollArea.widget()
    if filename := QFileDialog.getSaveFileName(
        window,
        "Save QR Code",
        f"{form.firstNameEdit.text()} {form.lastNameEdit.text()}.svg",
        "SVG Files (*.svg)",
    )[0]:
        window.qr_code.save(filename)
