from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QTableWidget, QTableWidgetItem, QHeaderView,QHBoxLayout
from PyQt5.QtCore import Qt,QSize
from PyQt5.QtGui import QFont, QIcon

class StudentsTableScreen(QWidget):
    def __init__(self, parent=None, students_data=None):
        super().__init__(parent)
        self.students_data = students_data or [] 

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

     
        title = QLabel("All Students")
        title.setFont(QFont("Segoe UI", 36, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: #5B8EE6;")
        self.layout.addWidget(title)

      
        self.table = QTableWidget()
        self.table.setStyleSheet("QTableWidget { background-color: #1E1E2E; color: #E0E0E0; border: 1px solid #333; border-radius: 10px; }")
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "Name", "Level", "GPA"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.layout.addWidget(self.table)

       
        self.update_table()

    def update_table(self):
        students = self.students_data
        self.table.setRowCount(len(students))

        for row, student in enumerate(students):
            self.table.setItem(row, 0, QTableWidgetItem(str(student.get_id())))
            self.table.setItem(row, 1, QTableWidgetItem(student.get_name()))
            self.table.setItem(row, 2, QTableWidgetItem(student.get_role()))
            self.table.setItem(row, 3, QTableWidgetItem(str(student.calculate_gpa())))