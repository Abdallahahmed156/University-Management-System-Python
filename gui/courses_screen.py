import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QPushButton,
    QTableWidget, QTableWidgetItem, QHeaderView, 
    QMessageBox, QInputDialog, QFormLayout, QDialog, 
    QLineEdit, QHBoxLayout, QSizePolicy, QLayout
)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QFont, QIcon

from university import University
from models.courses import Courses

class CoursesScreen(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.university = main_window.university
        self.main_window = main_window

        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(40, 40, 40, 40)
        self.layout.setSpacing(30)

        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.layout.setSizeConstraint(QLayout.SetNoConstraint)
        
        title = QLabel("Courses Management")
        title.setFont(QFont("Segoe UI", 36, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: #5B8EE6;")
        self.layout.addWidget(title)

        btn_show_all = QPushButton("Show All Courses")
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
        btn_show_all.clicked.connect(self.show_all_courses)

        btn_add = QPushButton("Add Course")
        btn_add.setFont(QFont("Segoe UI", 18, QFont.Bold))
        btn_add.setFixedSize(300, 70)
        btn_add.setStyleSheet(btn_show_all.styleSheet())
        self.layout.addWidget(btn_add, alignment=Qt.AlignCenter)
        btn_add.clicked.connect(self.add_course_dialog)

        btn_remove = QPushButton("Remove Course")
        btn_remove.setFont(QFont("Segoe UI", 18, QFont.Bold))
        btn_remove.setFixedSize(300, 70)
        btn_remove.setStyleSheet(btn_show_all.styleSheet())
        self.layout.addWidget(btn_remove, alignment=Qt.AlignCenter)
        btn_remove.clicked.connect(self.remove_course_dialog)

        btn_search = QPushButton("Search Course")
        btn_search.setFont(QFont("Segoe UI", 18, QFont.Bold))
        btn_search.setFixedSize(300, 70)
        btn_search.setStyleSheet(btn_show_all.styleSheet())
        self.layout.addWidget(btn_search, alignment=Qt.AlignCenter)
        btn_search.clicked.connect(self.search_course_dialog)

        btn_edit = QPushButton("Edit Course")
        btn_edit.setFont(QFont("Segoe UI", 18, QFont.Bold))
        btn_edit.setFixedSize(300, 70)
        btn_edit.setStyleSheet(btn_show_all.styleSheet())
        self.layout.addWidget(btn_edit, alignment=Qt.AlignCenter)
        btn_edit.clicked.connect(self.edit_course_dialog)

        
        self.table = QTableWidget()
        self.table.setHidden(True)
        self.table.setStyleSheet("QTableWidget { background-color: #1E1E2E; color: #E0E0E0; border: 1px solid #333; border-radius: 10px; }")
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Code", "Name", "Instructor ID", "Credits"])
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

    def show_all_courses(self):
        result = self.university.get_all_courses()
        if not result["success"]:
            QMessageBox.warning(self, "Error", result["message"])
            return

        courses = result["data"]

        self.main_window.stacked_widget.setCurrentWidget(self.main_window.courses_list_screen)

        self.main_window.courses_list_screen.courses_data = courses
        self.main_window.courses_list_screen.update_table()

    def add_course_dialog(self):
        dialog = AddCourseDialog(self)
        if dialog.exec_() == QDialog.Accepted and dialog.result:
            course = dialog.result
            result = self.university.add_course(course)
            if result['success']:
                QMessageBox.information(self, "Success", "Course added successfully")
            else:
                QMessageBox.warning(self, "Error", result["message"])

    def remove_course_dialog(self):
        code, ok = QInputDialog.getText(
            self,
            "Remove Course",
            "Enter Course Code:",
            text="",
            echo=QLineEdit.Normal
        )
        if ok and code.strip():
            result = self.university.remove_course(code.strip())
            if result["success"]:
                QMessageBox.information(self, "Success", "Course removed successfully")
            else:
                QMessageBox.warning(self, "Error", result["message"])

    def search_course_dialog(self):
        code, ok = QInputDialog.getText(self, "Search Course", "Enter Course Code:")
        if ok and code.strip():
            result = self.university.find_course(code.strip())
            if result["success"]:
                course = result["data"]
                dialog = CourseInfoDialog(course, self)
                dialog.exec_()
            else:
                QMessageBox.warning(self, "Not Found", result["message"])

    def edit_course_dialog(self):
        code, ok = QInputDialog.getText(self, "Edit Course", "Enter Course Code to edit:")
        if not ok or not code.strip():
            return

        try:
            course_code = code.strip()
            result = self.university.find_course(course_code)
            if not result["success"]:
                QMessageBox.warning(self, "Not Found", result["message"])
                return
            
            course_data = result["data"]

            dialog = AddCourseDialog(self)
            dialog.code_input.setText(course_data.get_course_code())
            dialog.code_input.setReadOnly(True)
            dialog.name_input.setText(course_data.get_course_name())
            dialog.instructor_id_input.setText(str(course_data.get_instructor_id()))
            dialog.credits_input.setText(str(course_data.get_credits()))

            if dialog.exec_() == QDialog.Accepted and dialog.result:                
                new_course = dialog.result
                update_result = self.university.edit_course(new_course)
                if update_result["success"]:
                    QMessageBox.information(self, "Success", "Course data updated successfully")
                    if not self.table.isHidden():
                        self.show_all_courses()
                else:
                    QMessageBox.warning(self, "Error", update_result["message"])

        except ValueError:
            QMessageBox.warning(self, "Error", "Invalid input")

class AddCourseDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Add New Course")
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
        self.setFixedSize(420, 320)

        layout = QFormLayout(self)

        self.code_input = QLineEdit()
        self.name_input = QLineEdit()
        self.credits_input = QLineEdit()
        self.instructor_id_input = QLineEdit()

        layout.addRow("Course Code:", self.code_input)
        layout.addRow("Name:", self.name_input)
        layout.addRow("Credits:", self.credits_input)
        layout.addRow("Instructor ID:", self.instructor_id_input)

        btn_save = QPushButton("Save")
        btn_save.setMinimumHeight(50)
        btn_save.setStyleSheet("background-color: #5B8EE6; color: white; border-radius: 20px; padding: 10px;")
        btn_save.clicked.connect(self.accept)
        layout.addRow(btn_save)

        self.result = None

    def accept(self):
        try:
            code = self.code_input.text().strip()
            name = self.name_input.text().strip()
            credits = self.credits_input.text().strip()
            instructor_id = self.instructor_id_input.text().strip()

            if not code or not name:
                QMessageBox.warning(self, "Error", "Code and Name cannot be empty")
                return

            try:
                credits = int(credits)
                if credits < 0:
                    QMessageBox.warning(self, "Error", "Credits must be a postive integer")
                    return
            except ValueError:
                QMessageBox.warning(self, "Error", "Invalid input: Credits must be a number")
                return

            if instructor_id == "":
                instructor_id = None
            else:
                try:
                    instructor_id = int(instructor_id)
                except ValueError:
                    QMessageBox.warning(self, "Error", "Invalid input: Instructor ID must be a number or left empty")
                    return

            course = Courses(code, name, credits, instructor_id)
            self.result = course
            super().accept()
        except ValueError as e :
            QMessageBox.warning(self, "Unexpected Error", f"An unexpected error occurred:\n{str(e)}")

class CourseInfoDialog(QDialog):
    def __init__(self, course, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Course Information")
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

        
        title = QLabel(f"Course Code: {course.get_course_code()}")
        title.setFont(QFont("Segoe UI", 20, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: #5B8EE6;")
        layout.addWidget(title)

        
        table = QTableWidget()
        table.setRowCount(4)
        table.setColumnCount(2)
        table.setHorizontalHeaderLabels(["Field", "Value"])
        table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        table.setEditTriggers(QTableWidget.NoEditTriggers)  
        table.setSelectionMode(QTableWidget.NoSelection)
        table.verticalHeader().setVisible(False)

        data = [
            ("Name", course.get_course_name()),
            ("Instructor ID", str(course.get_instructor_id())),
            ("Credits", str(course.get_credits())),
          
        ]

        for row, (field, value) in enumerate(data):
            table.setItem(row, 0, QTableWidgetItem(field))
            table.setItem(row, 1, QTableWidgetItem(str(value)))

        layout.addWidget(table)


        btn_close = QPushButton("Close")
        btn_close.setStyleSheet("background-color: #444; color: white; border-radius: 20px; padding: 10px;")
        btn_close.clicked.connect(self.accept)
        layout.addWidget(btn_close, alignment=Qt.AlignCenter)
