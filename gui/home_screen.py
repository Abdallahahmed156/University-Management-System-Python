from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QPixmap

class HomeScreen(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.layout = QVBoxLayout(self)
        self.layout.setAlignment(Qt.AlignCenter)
        self.layout.setSpacing(50)
        self.layout.setContentsMargins(25, 25, 25, 25)

   
        title = QLabel("Welcome in our university system")
        title.setFont(QFont("Segoe UI", 30, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: #5B8EE6;")
        self.layout.addWidget(title)

       
        self.layout.addStretch(1)

        image = QLabel()
        image.setPixmap(QPixmap("C:\\AI course\\python\\OOP Project 2\\gui\\assets\\computer.png"))  # ← غيّر المسار هنا لو لازم
        image.setScaledContents(True)
        image.setFixedSize(300, 300)
        self.layout.addWidget(image, alignment=Qt.AlignCenter)

    
        self.layout.addStretch(1)

     
        self.btn_start = QPushButton("Start")
        self.btn_start.setFont(QFont("Segoe UI", 24, QFont.Bold))
        self.btn_start.setFixedSize(300, 100)
        self.btn_start.setStyleSheet("""
            QPushButton {
                background-color: #5B8EE6;
                color: white;
                border-radius: 50px;
                border: none;
            }
            QPushButton:hover {
                background-color: #4A7DCB;
            }
            QPushButton:pressed {
                background-color: #3A6BB8;
            }
        """)
        self.layout.addWidget(self.btn_start, alignment=Qt.AlignCenter)
        self.btn_start.clicked.connect(self.parent().show_role_selection)

        self.layout.addStretch(1)