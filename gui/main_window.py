import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__))) 

from PyQt5.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QFrame,
    QApplication,
    QStackedWidget,
    QSizePolicy
)


       

from PyQt5.QtCore import Qt , QSize , QPropertyAnimation
from PyQt5.QtGui import QFont , QIcon 

from gui.home_screen import HomeScreen
from gui.role_selection_screen import RoleSelectionScreen
from gui.student_screen import StudentsScreen
from gui.student_table import StudentsTableScreen
from gui.instructor_screen import InstructorsScreen
from gui.instructor_table import InstructorsTableScreen
from gui.courses_screen import CoursesScreen
from gui.courses_list_screen import CoursesListScreen
from gui.enrollment_choice_screen import EnrollmentChoiceScreen
from gui.student_enrollment_screen import StudentEnrollmentScreen
from gui.student_courses_table_screen import StudentCoursesTableScreen
from gui.instructor_enrollment_screen import InstructorEnrollmentScreen
from gui.instructor_courses_table_screen import InstructorCoursesTableScreen
from university import University
      
class MainWindow (QMainWindow):
    def __init__(self):
        super().__init__()
        self.university = University("Modern Academy")
        self.setWindowTitle('University System')
        self.setGeometry(100,100,1200,800)

        self.setStyleSheet('QMainWindow{background-color: #0f1117;}')

        central_widget = QWidget()
       

        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0,0,0,0)
        main_layout.setSpacing(0)

                 
        
        self.sidebar = QFrame()
        self.sidebar.setGeometry(0, 0, 250, self.height())
        self.sidebar.setFixedWidth(250)
        self.sidebar.setMinimumWidth(70)
        self.sidebar.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Expanding)
        self.sidebar.setStyleSheet('background-color: #1E1E2E; border-right: 1px solid #333; border-radius: 5px;')
                   

        sidebar_layout = QVBoxLayout(self.sidebar)
        sidebar_layout.setContentsMargins(10,20,10,20)
        sidebar_layout.setSpacing(15)

        btn_toggle_sidebar = QPushButton('☰')
        btn_toggle_sidebar.setStyleSheet('''
            QPushButton{
             background-color: transparent;
             color: #E0E0E0;
             font-size: 24px;
             border: none;
             border-radius: 10px;                         
            }
             QPushButton:hover{
             background-color: #4A7DCB;                             
            }                          
        ''')
        btn_toggle_sidebar.setFixedSize(40, 40)
        sidebar_layout.addWidget(btn_toggle_sidebar, alignment=Qt.AlignLeft)
        btn_toggle_sidebar.clicked.connect(self.toggle_sidebar)
        title_label = QLabel("System Options")
        self.title_label = title_label
        title_label.setFont(QFont('Segoe UI',18,QFont.Bold))
        title_label.setStyleSheet('color: #5B8EE6;')
        title_label.setAlignment(Qt.AlignCenter)
        sidebar_layout.addWidget(title_label)

        sidebar_layout.addStretch(1)

        btn_home =QPushButton('Home')
        btn_home.setIcon(QIcon("C:\AI course\\python\\OOP Project 2\\gui\\assets\\home3.png"))
        btn_home.setIconSize(QSize(32, 32))
        btn_home.setStyleSheet('''
            QPushButton {
                background-color: transparent;
                color: #E0E0E0;
                font-size: 16px;
                padding: 12px;
                text-align: left;
                border: none;
                border-radius: 10px;                             
            }
            QPushButton:hover {
                background-color: #2A2A3E;
                border-left: 4px solid #5B8EE6;             
            }
        ''')
        sidebar_layout.addWidget(btn_home)
        btn_home.clicked.connect(lambda: self.stacked_widget.setCurrentWidget(self.home_screen))

        btn_student = QPushButton('Students')
        btn_student.setIcon(QIcon("C:\AI course\\python\\OOP Project 2\\gui\\assets\\graduated.png"))
        btn_student.setIconSize(QSize(32, 32))
        btn_student.setStyleSheet('''
            QPushButton {
                background-color: transparent;
                color: #E0E0E0;
                font-size: 16px;
                padding: 12px;
                text-align: left;
                border: none;
                border-radius: 10px;                                                         
            }
            QPushButton:hover {
                background-color: #2A2A3E;
                border-left: 4px solid #5B8EE6;                  
            }
        ''')
        sidebar_layout.addWidget(btn_student)
        btn_student.clicked.connect(self.show_students)

        btn_instructors = QPushButton("Instructors")
        btn_instructors.setIcon(QIcon("C:\AI course\\python\\OOP Project 2\\gui\\assets\\teacher.png"))
        btn_instructors.setIconSize(QSize(32, 32))
        btn_instructors.setStyleSheet('''
            QPushButton {
                background-color: transparent;
                color: #E0E0E0;
                font-size: 16px;
                padding: 12px;
                text-align: left;
                border: none;
                border-radius: 10px;                      
            }
            QPushButton:hover {
                background-color: #2A2A3E;
                border-left: 4px solid #5B8EE6;                     
            }
        ''')
        sidebar_layout.addWidget(btn_instructors)
        btn_instructors.clicked.connect(self.show_instructors)

        btn_courses = QPushButton("Courses")
        btn_courses.setIcon(QIcon("C:\AI course\\python\\OOP Project 2\\gui\\assets\\list (2).png"))
        btn_courses.setIconSize(QSize(32, 32))
        btn_courses.setStyleSheet('''
            QPushButton {
                background-color: transparent;
                color: #E0E0E0;
                font-size: 16px;
                padding: 12px;
                text-align: left;
                border: none;
                border-radius: 10px;                  
            }
            QPushButton:hover {
                background-color: #2A2A3E;
                border-left: 4px solid #5B8EE6;                  
            }
        ''')
        sidebar_layout.addWidget(btn_courses)
        btn_courses.clicked.connect(self.show_courses)

        btn_enrollments = QPushButton("Enrollments")
        btn_enrollments.setIcon(QIcon("C:\\AI course\\python\\OOP Project 2\\gui\\assets\\user.png"))  
        btn_enrollments.setIconSize(QSize(32, 32))
        btn_enrollments.setStyleSheet(btn_home.styleSheet())
        sidebar_layout.addWidget(btn_enrollments)

        btn_enrollments.clicked.connect(self.show_enrollment)

        sidebar_layout.addStretch(1)

        main_layout.addWidget(self.sidebar) 

        self.content_area = QWidget()
        self.content_layout = QVBoxLayout(self.content_area)
        self.content_layout.setContentsMargins(40, 40, 40, 40)
        self.content_layout.setSpacing(20) 

        self.content_layout.addStretch(1)

        

        
        main_layout.addWidget(self.content_area)
         
        self.stacked_widget = QStackedWidget()
        self.content_layout.addWidget(self.stacked_widget)

        self.home_screen = HomeScreen(self)
        self.role_selection_screen = RoleSelectionScreen(self)
        self.students_screen = StudentsScreen(self)
        self.student_table = StudentsTableScreen(self)
        self.instructors_screen = InstructorsScreen(self)
        self.instructor_table = InstructorsTableScreen(self)
        self.courses_screen = CoursesScreen(self)
        self.courses_list_screen = CoursesListScreen(self)
        self.enrollment_choice_screen= EnrollmentChoiceScreen(self)
        self.student_enrollment_screen = StudentEnrollmentScreen(self)
        self.student_courses_table = StudentCoursesTableScreen(self)
        self.instructor_enrollment_screen = InstructorEnrollmentScreen(self)
        self.instructor_courses_table = InstructorCoursesTableScreen(self)
        
        self.stacked_widget.addWidget(self.home_screen)
        self.stacked_widget.addWidget(self.role_selection_screen)
        self.stacked_widget.addWidget(self.students_screen)
        self.stacked_widget.setCurrentWidget(self.home_screen)
        self.stacked_widget.addWidget(self.student_table)
        self.stacked_widget.addWidget(self.instructors_screen)
        self.stacked_widget.addWidget(self.instructor_table)
        self.stacked_widget.addWidget(self.courses_screen)
        self.stacked_widget.addWidget(self.courses_list_screen)
        self.stacked_widget.addWidget(self.enrollment_choice_screen)
        self.stacked_widget.addWidget(self.student_enrollment_screen)
        self.stacked_widget.addWidget(self.student_courses_table)
        self.stacked_widget.addWidget(self.instructor_enrollment_screen)
        self.stacked_widget.addWidget(self.instructor_courses_table)
   
    def toggle_sidebar(self): 
       

        current_width = self.sidebar.width()
        self.animation = QPropertyAnimation(self.sidebar,b"maximumWidth")
        self.animation.setDuration(300)
        if current_width>100:
            self.animation.setStartValue(current_width)
            self.animation.setEndValue(70)
            self.animation.finished.connect(lambda: self.hide_sidebar_tittle())
        else:
            self.animation.setStartValue(current_width)
            self.animation.setEndValue(250)
            self.animation.finished.connect(lambda: self.show_sidebar_title())
        self.animation.start() 
    def hide_sidebar_tittle(self):
        self.title_label.setVisible(False)
    def show_sidebar_title(self):
        self.title_label.setVisible(True)

    def show_role_selection(self):
        self.stacked_widget.setCurrentWidget(self.role_selection_screen ) 

    def go_back(self):
        current_index = self.stacked_widget.currentIndex()
        if current_index > 0:
            self.stacked_widget.setCurrentIndex(current_index - 1)
        else:
            print("No previous page")  

    def show_role_selection(self):
        self.stacked_widget.setCurrentWidget(self.role_selection_screen)

    def show_students(self):
        self.stacked_widget.setCurrentWidget(self.students_screen)

    def show_instructors(self):
        self.stacked_widget.setCurrentWidget(self.instructors_screen)                

    def show_courses(self):
        self.stacked_widget.setCurrentWidget(self.courses_screen) 

    def show_enrollment(self):
        self.stacked_widget.setCurrentWidget(self.enrollment_choice_screen)   

    def show_student_enrollment(self):
        self.stacked_widget.setCurrentWidget(self.student_enrollment_screen) 

    def show_student_courses(self):
        self.stacked_widget.setCurrentWidget(self.student_courses_table)                   
 

    def show_instructor_enrollment(self):
        self.stacked_widget.setCurrentWidget(self.instructor_enrollment_screen)

    def show_instructor_courses(self):
        self.stacked_widget.setCurrentWidget(self.instructor_courses_table)