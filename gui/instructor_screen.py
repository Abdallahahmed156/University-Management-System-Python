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
from models.instructor import Instructor

    
class InstructorsScreen(QWidget):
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
        
        title = QLabel("Instructors Management")
        title.setFont(QFont("Segoe UI", 36, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: #5B8EE6;")
        self.layout.addWidget(title)

       
        btn_show_all = QPushButton("Show All Instructors")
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
        btn_show_all.clicked.connect(self.show_all_instructors)

        btn_add = QPushButton("Add Instructor")
        btn_add.setFont(QFont("Segoe UI", 18, QFont.Bold))
        btn_add.setFixedSize(300, 70)
        btn_add.setStyleSheet(btn_show_all.styleSheet())
        self.layout.addWidget(btn_add, alignment=Qt.AlignCenter)
        btn_add.clicked.connect(self.add_instructor_dialog)

        btn_remove = QPushButton("Remove Instructor")
        btn_remove.setFont(QFont("Segoe UI", 18, QFont.Bold))
        btn_remove.setFixedSize(300, 70)
        btn_remove.setStyleSheet(btn_show_all.styleSheet())
        self.layout.addWidget(btn_remove, alignment=Qt.AlignCenter)
        btn_remove.clicked.connect(self.remove_instructor_dialog)

        btn_search = QPushButton("Search Instructor")
        btn_search.setFont(QFont("Segoe UI", 18, QFont.Bold))
        btn_search.setFixedSize(300, 70)
        btn_search.setStyleSheet(btn_show_all.styleSheet())
        self.layout.addWidget(btn_search, alignment=Qt.AlignCenter)
        btn_search.clicked.connect(self.search_instructor_dialog)

        btn_edit = QPushButton("Edit Instructor")
        btn_edit.setFont(QFont("Segoe UI", 18, QFont.Bold))
        btn_edit.setFixedSize(300, 70)
        btn_edit.setStyleSheet(btn_show_all.styleSheet())  
        self.layout.addWidget(btn_edit, alignment=Qt.AlignCenter)
        btn_edit.clicked.connect(self.edit_instructor_dialog)

       
        self.table = QTableWidget()
        self.table.setHidden(True)
        self.table.setStyleSheet("QTableWidget { background-color: #1E1E2E; color: #E0E0E0; border: 1px solid #333; border-radius: 10px; }")
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "Name", "Department", "Salary"])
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

        btn_back.clicked.connect(self.main_window.show_role_selection)

    def show_all_instructors(self):
        result = self.university.show_all_instructors()
        if not result["success"]:
            QMessageBox.warning(self, "Error", result["message"])
            return

        instructors = result["data"]

        self.main_window.stacked_widget.setCurrentWidget(self.main_window.instructor_table)

       
        self.main_window.instructor_table.instructors_data = instructors
        self.main_window.instructor_table.update_table()

    def add_instructor_dialog(self):
        dialog = AddInstructorDialog(self)
        if dialog.exec_() == QDialog.Accepted and dialog.result:
            instructor = dialog.result['instructor']
           

            result = self.university.add_instructor(instructor)
            if result['success']:
                QMessageBox.information(self, "Success", "Instructor added successfully")
            else:
                QMessageBox.warning(self, "Error", result["message"])    
    def remove_instructor_dialog(self):
        id_text, ok = QInputDialog.getText(
            self,
            "Remove Instructor",
            "Enter Instructor ID:",
            text="",
            echo=QLineEdit.Normal
            )
        if ok and id_text.strip():
            try:
                inst_id = int(id_text.strip())
                result = self.university.remove_instructor(inst_id)
                if result["success"]:
                    QMessageBox.information(self, "Success", "Instructor removed successfully")
                else:
                    QMessageBox.warning(self, "Error", result["message"])
            except ValueError:
                QMessageBox.warning(self, "Error", "ID must be a number")

    def search_instructor_dialog(self):
        id_text, ok = QInputDialog.getText(self, "Search Instructor", "Enter Instructor ID:")
        if ok and id_text.strip():
            try:
                inst_id = int(id_text.strip())
                result = self.university.find_instructor(inst_id)
                if result["success"]:
                    instructor = result["data"]
                    dialog = InstructorInfoDialog(instructor, self)
                    dialog.exec_()
                else:
                    QMessageBox.warning(self, "Not Found", result["message"])
            except ValueError:
                QMessageBox.warning(self, "Error", "ID must be a number")

    def edit_instructor_dialog(self):
        id_text, ok = QInputDialog.getText(self, "Edit Instructor", "Enter Instructor ID to edit:")
        if not ok or not id_text.strip():
            return

        try:
            inst_id = int(id_text.strip())
            result = self.university.find_instructor(inst_id)
            if not result["success"]:
                QMessageBox.warning(self, "Not Found", result["message"])
                return
            
            instructor_data = result["data"]

            dialog = AddInstructorDialog(self)
            dialog.id_input.setText(str(inst_id))
            dialog.id_input.setReadOnly(True)
            dialog.name_input.setText(instructor_data.get_name())
            dialog.department_input.setText(instructor_data.get_department()())
            

            if dialog.exec_() == QDialog.Accepted and dialog.result:                
                new_instructor = dialog.result["instructor"]

                update_result = self.university.edit_instructor(new_instructor)
                if update_result["success"]:
                    QMessageBox.information(self, "Success", "Instructor updated successfully")
                    if not self.table.isHidden():
                        self.show_all_instructors()
                else:
                    QMessageBox.warning(self, "Error", update_result["message"])

        except ValueError:
            QMessageBox.warning(self, "Error", "ID must be a number")

   

class AddInstructorDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Add New Instructor")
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
        self.setFixedSize(420, 320)  
        
        layout = QFormLayout(self)

        self.id_input = QLineEdit()
        self.name_input = QLineEdit()
        self.department_input = QLineEdit()
        
       

        layout.addRow("ID:", self.id_input)
        layout.addRow("Name:", self.name_input)
        layout.addRow("Department:", self.department_input)
        

        btn_save = QPushButton("Save")
        btn_save.setMinimumHeight(50)
        btn_save.setStyleSheet("background-color: #5B8EE6; color: white; border-radius: 20px; padding: 10px;")
        btn_save.clicked.connect(self.accept)
        layout.addRow(btn_save)

        self.result = None

    def accept(self):
        try:
            inst_id = int(self.id_input.text().strip())
            inst_name = self.name_input.text().strip()
            department = self.department_input.text().strip()
           

            if not inst_name:
                raise ValueError("Name cannot be empty")

            instructor = Instructor(inst_id, inst_name, department)

            self.result = {
                "instructor": instructor,
            }
            super().accept()
        except ValueError:
            QMessageBox.warning(self, "Error...", "ID must be a number")
        except Exception as e:
            QMessageBox.critical(self, "Unexpected Error", str(e))

class InstructorInfoDialog(QDialog):
    def __init__(self, instructor, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Instructor Information")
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

     
        title = QLabel(f"Instructor ID: {instructor.get_id()}")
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
            ("Name", instructor.get_name()),
            ("Department", instructor.get_department()())
        ]

        for row, (field, value) in enumerate(data):
            table.setItem(row, 0, QTableWidgetItem(field))
            table.setItem(row, 1, QTableWidgetItem(str(value)))

        layout.addWidget(table)

   
        btn_close = QPushButton("Close")
        btn_close.setStyleSheet("background-color: #444; color: white; border-radius: 20px; padding: 10px;")
        btn_close.clicked.connect(self.accept)
        layout.addWidget(btn_close, alignment=Qt.AlignCenter)