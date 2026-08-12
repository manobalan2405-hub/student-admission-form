import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QRadioButton, QComboBox, QPushButton,
    QVBoxLayout, QHBoxLayout, QMessageBox
)


class StudentAdmissionForm(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Student Admission Registration Form")
        self.setGeometry(200, 200, 400, 350)

        # Name
        self.name_label = QLabel("Student Name:")
        self.name_input = QLineEdit()

        # Age
        self.age_label = QLabel("Age:")
        self.age_input = QLineEdit()

        # Gender
        self.gender_label = QLabel("Gender:")
        self.male = QRadioButton("Male")
        self.female = QRadioButton("Female")

        gender_layout = QHBoxLayout()
        gender_layout.addWidget(self.male)
        gender_layout.addWidget(self.female)

        # Course
        self.course_label = QLabel("Course:")
        self.course_combo = QComboBox()
        self.course_combo.addItems([
            "Select Course",
            "B.Sc Computer Science",
            "BCA",
            "B.Com",
            "BBA"
        ])

        # Mobile Number
        self.mobile_label = QLabel("Mobile Number:")
        self.mobile_input = QLineEdit()

        # Register Button
        self.register_btn = QPushButton("Register")
        self.register_btn.clicked.connect(self.validate_form)

        # Layout
        layout = QVBoxLayout()

        layout.addWidget(self.name_label)
        layout.addWidget(self.name_input)

        layout.addWidget(self.age_label)
        layout.addWidget(self.age_input)

        layout.addWidget(self.gender_label)
        layout.addLayout(gender_layout)

        layout.addWidget(self.course_label)
        layout.addWidget(self.course_combo)

        layout.addWidget(self.mobile_label)
        layout.addWidget(self.mobile_input)

        layout.addWidget(self.register_btn)

        self.setLayout(layout)

    def validate_form(self):
        name = self.name_input.text().strip()
        age = self.age_input.text().strip()
        mobile = self.mobile_input.text().strip()
        course = self.course_combo.currentText()

        # Name Validation
        if name == "":
            QMessageBox.warning(
                self, "Error", "Please enter student name."
            )
            return

        # Age Validation
        if not age.isdigit() or int(age) < 16:
            QMessageBox.warning(
                self, "Error", "Enter a valid age (16 or above)."
            )
            return

        # Gender Validation
        if not (self.male.isChecked() or self.female.isChecked()):
            QMessageBox.warning(
                self, "Error", "Please select gender."
            )
            return

        # Course Validation
        if course == "Select Course":
            QMessageBox.warning(
                self, "Error", "Please select a course."
            )
            return

        # Mobile Validation
        if not (mobile.isdigit() and len(mobile) == 10):
            QMessageBox.warning(
                self, "Error",
                "Enter a valid 10-digit mobile number."
            )
            return

        # Success Message
        QMessageBox.information(
            self,
            "Success",
            "Student Admission Registered Successfully!"
        )


# Main Program
app = QApplication(sys.argv)
window = StudentAdmissionForm()
window.show()
sys.exit(app.exec())