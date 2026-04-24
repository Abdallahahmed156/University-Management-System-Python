from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QHBoxLayout
from PyQt5.QtCore import Qt,QSize
from PyQt5.QtGui import QFont, QIcon

class EnrollmentChoiceScreen(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(30)

        title = QLabel("Enrollments")
        title.setFont(QFont("Segoe UI", 36, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: #5B8EE6;")
        layout.addWidget(title)

        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(50)
        layout.addLayout(buttons_layout)

       
        btn_enroll_student = QPushButton("Enroll Student")
        btn_enroll_student.setFont(QFont("Segoe UI", 20, QFont.Bold))
        btn_enroll_student.setFixedSize(280, 280)
        btn_enroll_student.setStyleSheet("""
            QPushButton {
                background-color: #5B8EE6;
                color: white;
                border-radius: 30px;
                border: none;
            }
            QPushButton:hover {
                background-color: #4A7DCB;
            }
        """)
        buttons_layout.addWidget(btn_enroll_student, alignment=Qt.AlignCenter)
        btn_enroll_student.clicked.connect(self.parent().show_student_enrollment)

       
        btn_enroll_instructor = QPushButton("Enroll Instructor")
        btn_enroll_instructor.setFont(QFont("Segoe UI", 20, QFont.Bold))
        btn_enroll_instructor.setFixedSize(280, 280)
        btn_enroll_instructor.setStyleSheet("""
            QPushButton {
                background-color: #5B8EE6;
                color: white;
                border-radius: 30px;
                border: none;
            }
            QPushButton:hover {
                background-color: #4A7DCB;
            }
        """)
        buttons_layout.addWidget(btn_enroll_instructor, alignment=Qt.AlignCenter)
        btn_enroll_instructor.clicked.connect(self.parent().show_instructor_enrollment)

      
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
        layout.addLayout(top_layout)

        btn_back.clicked.connect(self.parent().show_role_selection)

        layout.addStretch(1)