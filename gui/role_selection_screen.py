from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton,QHBoxLayout
from PyQt5.QtCore import Qt,QSize
from PyQt5.QtGui import QFont,QIcon

class RoleSelectionScreen(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.layout = QVBoxLayout(self)
        self.layout.setAlignment(Qt.AlignCenter)
        self.layout.setSpacing(25)
        self.layout.setContentsMargins(40, 40, 40, 40)

       
        title = QLabel("What admin are you ? ")
        title.setFont(QFont("Segoe UI", 40, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: #5B8EE6;")
        self.layout.addWidget(title)

        self.layout.addStretch(1)

        header_layout = QHBoxLayout()
        header_layout.setContentsMargins(20, 10, 20, 10)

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
        header_layout.addWidget(btn_back)
        btn_back.clicked.connect(self.parent().go_back)
        header_layout.addStretch(1)
        self.layout.addLayout(header_layout)

        btn_student = QPushButton("student admin")
        btn_student.setFont(QFont("Segoe UI", 24, QFont.Bold))
        btn_student.setFixedSize(350, 120)
        btn_student.setStyleSheet("""
            QPushButton {
                background-color: #5B8EE6;
                color: white;
                border-radius: 60px;
                border: none;
            }
            QPushButton:hover {
                background-color: #4A7DCB;
            }
            QPushButton:pressed {
                background-color: #3A6BB8;
            }
        """)
        self.layout.addWidget(btn_student, alignment=Qt.AlignCenter)
        btn_student.clicked.connect(self.parent().show_students)

        btn_instructor = QPushButton("instructor admin")
        btn_instructor.setFont(QFont("Segoe UI", 24, QFont.Bold))
        btn_instructor.setFixedSize(350, 120)
        btn_instructor.setStyleSheet(btn_student.styleSheet())
        self.layout.addWidget(btn_instructor, alignment=Qt.AlignCenter)
        btn_instructor.clicked.connect(self.parent().show_instructors)

        btn_course = QPushButton("course admin")
        btn_course.setFont(QFont("Segoe UI", 24, QFont.Bold))
        btn_course.setFixedSize(350, 120)
        btn_course.setStyleSheet(btn_student.styleSheet())
        self.layout.addWidget(btn_course, alignment=Qt.AlignCenter)
        btn_course.clicked.connect(self.parent().show_courses)

        btn_enrollments = QPushButton("Enrollments")
        btn_enrollments.setFont(QFont("Segoe UI", 24, QFont.Bold))
        btn_enrollments.setFixedSize(350, 120)
        btn_enrollments.setStyleSheet(btn_student.styleSheet())
        self.layout.addWidget(btn_enrollments, alignment=Qt.AlignCenter)
        btn_enrollments.clicked.connect( self.parent().show_enrollment)
       
        self.layout.addStretch(1)