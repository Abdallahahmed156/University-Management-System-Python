from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QTableWidget, QTableWidgetItem, QHeaderView, QHBoxLayout
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QFont, QIcon

class StudentCoursesTableScreen(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.courses_data = [] 

        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(40, 40, 40, 40)
        self.layout.setSpacing(20)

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
        btn_back.clicked.connect(self.parent().go_back)
     
        title = QLabel("Student's Courses")
        title.setFont(QFont("Segoe UI", 36, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: #5B8EE6;")
        self.layout.addWidget(title)
     
        self.table = QTableWidget()
        self.table.setStyleSheet("QTableWidget { background-color: #1E1E2E; color: #E0E0E0; border: 1px solid #333; border-radius: 10px; }")
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["Code", "Name", "Grade"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.layout.addWidget(self.table)
       
        self.update_table()

    def update_table(self):
        courses = self.courses_data
        self.table.setRowCount(len(courses))
        for row, course in enumerate(courses):
            self.table.setItem(row, 0, QTableWidgetItem(course[0])) 
            self.table.setItem(row, 1, QTableWidgetItem(course[1]))  
            self.table.setItem(row, 2, QTableWidgetItem(str(course[2])))  
            