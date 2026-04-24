from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QMessageBox, QInputDialog, QFormLayout, QDialog, QLineEdit, QComboBox, QHBoxLayout, QSizePolicy, QLayout
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QFont, QIcon

from university import University
from models.courses import Courses


class StudentEnrollmentScreen(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.university = main_window.university
        self.main_window = main_window

        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(40, 40, 40, 40)
        self.layout.setSpacing(20)

        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.layout.setSizeConstraint(QLayout.SetNoConstraint)

        title = QLabel("Student Enrollment")
        title.setFont(QFont("Segoe UI", 36, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: #5B8EE6;")
        self.layout.addWidget(title)

        btn_enroll = QPushButton("Enroll in Course")
        btn_enroll.setFont(QFont("Segoe UI", 18, QFont.Bold))
        btn_enroll.setFixedSize(350, 100)
        btn_enroll.setStyleSheet("""
            QPushButton {
                background-color: #5B8EE6;
                color: white;
                border-radius: 35px;
                border: none;
            }
            QPushButton:hover {
                background-color: #4A7DCB;
            }
        """)
        self.layout.addWidget(btn_enroll, alignment=Qt.AlignCenter)
        btn_enroll.clicked.connect(self.enroll_student_dialog)

        btn_remove = QPushButton("Remove from Course")
        btn_remove.setFont(QFont("Segoe UI", 18, QFont.Bold))
        btn_remove.setFixedSize(350, 100)
        btn_remove.setStyleSheet(btn_enroll.styleSheet())
        self.layout.addWidget(btn_remove, alignment=Qt.AlignCenter)
        btn_remove.clicked.connect(self.remove_from_course_dialog)

        btn_show_courses = QPushButton("Show Student Courses")
        btn_show_courses.setFont(QFont("Segoe UI", 18, QFont.Bold))
        btn_show_courses.setFixedSize(350, 100)
        btn_show_courses.setStyleSheet(btn_enroll.styleSheet())
        self.layout.addWidget(btn_show_courses, alignment=Qt.AlignCenter)
        btn_show_courses.clicked.connect(self.show_student_courses)

    
        btn_back = QPushButton()
        btn_back.setIcon(QIcon("C:\\AI course\\python\\OOP Project 2\\gui\\assets\\back.png"))
        btn_back.setIconSize(QSize(48, 48))
        btn_back.setFixedSize(60, 60)
        btn_back.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                border: none;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 0.1);
                border-radius: 30px;
            }
        """)
        top_layout = QHBoxLayout()
        top_layout.addWidget(btn_back, alignment=Qt.AlignLeft | Qt.AlignTop)
        top_layout.addStretch(1)
        self.layout.addLayout(top_layout)

        btn_back.clicked.connect(self.main_window.go_back)

    def enroll_student_dialog(self):
        dialog = EnrollStudentDialog(self)
        if dialog.exec_() == QDialog.Accepted and dialog.result:
            stu_id = dialog.result["stu_id"]
            course_code = dialog.result["course_code"]
            result = self.university.enroll_student_in_course(stu_id, course_code)
            if result["success"]:
                QMessageBox.information(self, "Success", "Student enrolled successfully")
            else:
                QMessageBox.warning(self, "Error", result["message"])

    def remove_from_course_dialog(self):
        id_text, ok = QInputDialog.getText(self, "Remove from Course", "Enter Student ID:")
        if ok:
            try:
                stu_id = int(id_text)
                code, ok = QInputDialog.getText(self, "Remove from Course", "Enter Course Code:")
                if ok:
                    result = self.university.remove_student_from_course(stu_id, code.strip())
                    if result["success"]:
                        QMessageBox.information(self, "Success", "Student removed from course successfully")
                    else:
                        QMessageBox.warning(self, "Error", result["message"])
            except ValueError:
                QMessageBox.warning(self, "Error", "ID must be a number")

    def show_student_courses(self):
        id_text, ok = QInputDialog.getText(self, "Show Student's Courses", "Enter Student ID:")
        if ok:
            try:
                stu_id = int(id_text)
                result = self.university.get_student_courses(stu_id)
                if not result["success"]:
                    QMessageBox.warning(self, "Error", result["message"])
                    return

                courses = result["data"]

                self.main_window.stacked_widget.setCurrentWidget(self.main_window.student_courses_table)

                self.main_window.student_courses_table.courses_data = courses
                self.main_window.student_courses_table.update_table()
            except ValueError:
                QMessageBox.warning(self, "Error", "ID must be a number")

class EnrollStudentDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Enroll Student in Course")
        self.setStyleSheet("""
            QDialog {
                background-color: #1E1E2E;
                color: #E0E0E0;
            }
            QLabel {
                color: #E0E0E0;
                font-size: 14px;
            }
            QLineEdit {
                background-color: #2A2A3E;
                color: #E0E0E0;
                border: 1px solid #444;
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
            }
            QPushButton {
                background-color: #5B8EE6;
                color: white;
                border-radius: 20px;
                padding: 12px;
                font-size: 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #4A7DCB;
            }
        """)
        self.setFixedSize(420, 220)

        layout = QFormLayout(self)

        self.stu_id_input = QLineEdit()
        self.course_code_input = QLineEdit()

        layout.addRow("Student ID:", self.stu_id_input)
        layout.addRow("Course Code:", self.course_code_input)

        btn_save = QPushButton("Enroll")
        btn_save.setMinimumHeight(50)
        layout.addRow(btn_save)

        btn_save.clicked.connect(self.accept)

        self.result = None

    def accept(self):
        try:
            stu_id = int(self.stu_id_input.text().strip())
            course_code = self.course_code_input.text().strip()

            if not course_code:
                raise ValueError("Course Code cannot be empty")

            self.result = {
                "stu_id": stu_id,
                "course_code": course_code
            }
            super().accept()
        except ValueError:
            QMessageBox.warning(self, "Error", "Invalid input: Check ID is number")