import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from PyQt5.QtWidgets import (
QWidget, QVBoxLayout, QLabel, QPushButton,
QTableWidget, QTableWidgetItem, QHeaderView, 
QMessageBox, QInputDialog, QFormLayout, QDialog, 
QLineEdit, QComboBox,QHBoxLayout,QSizePolicy,QLayout
)
from PyQt5.QtCore import Qt,QSize
from PyQt5.QtGui import QFont,QIcon

from university import University
from models.students import UnderGraduateStudent, GraduateStudent

    
class StudentsScreen(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.university = main_window.university
        self.main_window = main_window


        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(40, 40, 40, 40)
        self.layout.setSpacing(30)

        self.content_container = QWidget()
        self.content_layout = QVBoxLayout(self.content_container)


        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.layout.setSizeConstraint(QLayout.SetNoConstraint)
        
        title = QLabel("Students Management")
        title.setFont(QFont("Segoe UI", 36, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: #5B8EE6;")
        self.layout.addWidget(title)

       
        btn_show_all = QPushButton("Show All Students")
        btn_show_all.setFont(QFont("Segoe UI", 18, QFont.Bold))
        btn_show_all.setFixedSize(300, 70)
        btn_show_all.setStyleSheet("""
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
        self.layout.addWidget(btn_show_all, alignment=Qt.AlignCenter)
        btn_show_all.clicked.connect(self.show_all_students)

        btn_add = QPushButton("Add Student")
        btn_add.setFont(QFont("Segoe UI", 18, QFont.Bold))
        btn_add.setFixedSize(300, 70)
        btn_add.setStyleSheet(btn_show_all.styleSheet())
        self.layout.addWidget(btn_add, alignment=Qt.AlignCenter)
        btn_add.clicked.connect(self.add_student_dialog)

        btn_remove = QPushButton("Remove Student")
        btn_remove.setFont(QFont("Segoe UI", 18, QFont.Bold))
        btn_remove.setFixedSize(300, 70)
        btn_remove.setStyleSheet(btn_show_all.styleSheet())
        self.layout.addWidget(btn_remove, alignment=Qt.AlignCenter)
        btn_remove.clicked.connect(self.remove_student_dialog)

        btn_search = QPushButton("Search Student")
        btn_search.setFont(QFont("Segoe UI", 18, QFont.Bold))
        btn_search.setFixedSize(300, 70)
        btn_search.setStyleSheet(btn_show_all.styleSheet())
        self.layout.addWidget(btn_search, alignment=Qt.AlignCenter)
        btn_search.clicked.connect(self.search_student_dialog)

        btn_edit = QPushButton("Edit Student")
        btn_edit.setFont(QFont("Segoe UI", 18, QFont.Bold))
        btn_edit.setFixedSize(300, 70)
        btn_edit.setStyleSheet(btn_show_all.styleSheet())  
        self.layout.addWidget(btn_edit, alignment=Qt.AlignCenter)
        btn_edit.clicked.connect(self.edit_student_dialog)

       
        self.table = QTableWidget()
        self.table.setHidden(True)
        self.table.setStyleSheet("QTableWidget { background-color: #1E1E2E; color: #E0E0E0; border: 1px solid #333; border-radius: 10px; }")
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "Name", "Level", "GPA"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.layout.addWidget(self.table)

        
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

    def show_all_students(self):
        result = self.university.show_all_students()
        if not result["success"]:
            QMessageBox.warning(self, "Error", result["message"])
            return

        students = result["data"]

      
        self.main_window.stacked_widget.setCurrentWidget(self.main_window.student_table)

       
        self.main_window.student_table.students_data = students
        self.main_window.student_table.update_table()

    def add_student_dialog(self):
        dialog = AddStudentDialog(self)
        if dialog.exec_() == QDialog.Accepted and dialog.result:
            student = dialog.result['student']
          

            result = self.university.add_student(student)
            if result['success']:
                QMessageBox.information(self, "Success", "Student added successfully")
            else:
                QMessageBox.warning(self, "Error", result["message"])    
   
    def remove_student_dialog(self):
        id_text, ok = QInputDialog.getText(
            self,
            "Remove Student",
            "Enter Student ID:",
            text="",
            echo=QLineEdit.Normal
            )
        if ok and id_text.strip():
            try:
                stu_id = int(id_text.strip())
                result = self.university.remove_student(stu_id)
                if result["success"]:
                    QMessageBox.information(self, "Success", "Student removed successfully")
                else:
                    QMessageBox.warning(self, "Error", result["message"])
            except ValueError:
                QMessageBox.warning(self, "Error", "ID must be a number")

    def search_student_dialog(self):
        id_text, ok = QInputDialog.getText(self, "Search Student", "Enter Student ID:")
        if ok and id_text.strip():
            try:
                stu_id = int(id_text.strip())
                result = self.university.find_student(stu_id)
                if result["success"]:
                    student = result["data"]
                    dialog = StudentInfoDialog(student, self)
                    dialog.exec_()
                else:
                    QMessageBox.warning(self, "Nit Found", result["message"])
            except ValueError:
                QMessageBox.warning(self, "Error", "ID must be a number")

    def edit_student_dialog(self):
        id_text, ok = QInputDialog.getText(self, "Edit Student", "Enter Student ID to edit:")
        if not ok or not id_text.strip():
            return

        try:
            stu_id = int(id_text.strip())
            result = self.university.find_student(stu_id)
            if not result["success"]:
                QMessageBox.warning(self, "Not Found", result["message"])
                return
            
            student_data = result["data"]

            dialog = AddStudentDialog(self)
            dialog.id_input.setText(str(stu_id))
            dialog.id_input.setReadOnly(True)
            dialog.name_input.setText(student_data.get_name())
            dialog.level_combo.setCurrentText(student_data.get_role() if hasattr(student_data, 'get_level') else "Undergraduate")

            if dialog.exec_() == QDialog.Accepted and dialog.result:                
                new_student = dialog.result["student"]

                update_result = self.university.edit_student(new_student)
                if update_result["success"]:
                    QMessageBox.information(self, "Success", "Student updated successfully")
                    if not self.table.isHidden():
                        self.show_all_students()
                else:
                    QMessageBox.warning(self, "Error", update_result["message"])

        except ValueError:
            QMessageBox.warning(self, "Error", "ID must be a number")

   

class AddStudentDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Add New Student")
        self.setStyleSheet("""
            QDialog {
                background-color: #1E1E2E;
                color: #E0E0E0;
            }
            QLabel {
                color: #E0E0E0;
                font-size: 14px;
            }
            QLineEdit, QComboBox {
                background-color: #2A2A3E;
                color: #E0E0E0;
                border: 1px solid #444;
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
            }
            QComboBox::drop-down {
                border: 0px;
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

        self.id_input = QLineEdit()
        self.name_input = QLineEdit()
        self.level_combo = QComboBox()
        self.level_combo.addItems(["Undergraduate", "Graduate"])

       
        layout.addRow("ID:", self.id_input)
        layout.addRow("Name:", self.name_input)
        layout.addRow("Level:", self.level_combo)
       

        btn_save = QPushButton("Save")
        btn_save.setMinimumHeight(50)
        btn_save.setStyleSheet("background-color: #5B8EE6; color: white; border-radius: 20px; padding: 10px;")
        btn_save.clicked.connect(self.accept)
        layout.addRow(btn_save)

        self.result = None

    def accept(self):
        try:
            stu_id = int(self.id_input.text().strip())
            stu_name = self.name_input.text().strip()
            type = self.level_combo.currentText()
           

            if not stu_name:
                raise ValueError("Name cannot be empty")

            if type == "Undergraduate":
                student = UnderGraduateStudent(stu_id, stu_name)
            elif type == "Graduate":
                student = GraduateStudent(stu_id, stu_name)

            self.result = {
                "student": student,
            }
            super().accept()
        except ValueError:
            QMessageBox.warning(self, "Error", "ID must be a number")
        except Exception as e:
            QMessageBox.critical(self, "Unexpected Error")

class StudentInfoDialog(QDialog):
    def __init__(self, student, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Student Information")
        self.setStyleSheet("""
            QDialog {
                background-color: #1E1E2E;
                color: #E0E0E0;
            }
            QLabel {
                color: #E0E0E0;
                font-size: 15px;
            }
            QTableWidget {
                background-color: #2A2A3E;
                color: #E0E0E0;
                border: 1px solid #444;
                border-radius: 8px;
                gridline-color: #444;
            }
        """)
        self.setFixedSize(450, 350)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

     
        title = QLabel(f"Student ID: {student.get_id()}")
        title.setFont(QFont("Segoe UI", 20, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: #5B8EE6;")
        layout.addWidget(title)

        
        table = QTableWidget()
        table.setRowCount(5)
        table.setColumnCount(2)
        table.setHorizontalHeaderLabels(["Field", "Value"])
        table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        table.setEditTriggers(QTableWidget.NoEditTriggers)  
        table.setSelectionMode(QTableWidget.NoSelection)
        table.verticalHeader().setVisible(False)

        data = [
            ("Name", student.get_name()),
            ("Role", student.get_role()),
            ("Level", student.get_level() if hasattr(student, 'get_level') else "N/A"),
            ("GPA", f"{student.calculate_gpa():.2f}" if hasattr(student, 'calculate_gpa') else "N/A"),
            ("Join Date", student.join_date if hasattr(student, 'join_date') else "N/A")
        ]

        for row, (field, value) in enumerate(data):
            table.setItem(row, 0, QTableWidgetItem(field))
            table.setItem(row, 1, QTableWidgetItem(str(value)))

        layout.addWidget(table)

       
        btn_close = QPushButton("Close")
        btn_close.setStyleSheet("background-color: #444; color: white; border-radius: 20px; padding: 10px;")
        btn_close.clicked.connect(self.accept)
        layout.addWidget(btn_close, alignment=Qt.AlignCenter)    