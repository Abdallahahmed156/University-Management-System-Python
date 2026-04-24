from models.person import Person
from database import find_course
class Student(Person):
    def __init__(self, id:int, name:str):
        super().__init__(id, name)
        self.__enrollments = {} #course: grade
        
        
    def enroll_in_course(self, course):
        if course.get_course_code() in self.__enrollments:
            raise ValueError(f"Already enrolled in {course.get_course_code()}")
        self.__enrollments[course.get_course_code()] = 0

    
    
    def add_grade(self, course_code, grade):
        if course_code not in self.__enrollments:
            raise ValueError(f"Course {course_code} not enrolled")
        if not 0 <= grade <= 100:
            raise ValueError("Grade must be between 0 and 100")
        self.__enrollments[course_code] = float(grade)
        
    def calculate_gpa(self):
        if not self.__enrollments:
            return 0.0
        
        total_points = 0.0
        total_credits = 0

        for course_code , grade in self.__enrollments.items():
            course = find_course(course_code)
            if not course['success']:
                return f'Course {course_code} not fount'
            course_data = course['data']
            credits = course_data[2]

            total_points += grade *credits
            total_credits += credits

        gpa= round(total_points / total_credits, 2) 

        if gpa >= 4.00:
            letter = "A+"
        elif gpa >= 3.70:
            letter = "A"
        elif gpa >= 3.30:
            letter = "A-"
        elif gpa >= 3.00:
            letter = "B+"
        elif gpa >= 2.70:
            letter = "B"
        elif gpa >= 2.30:
            letter = "B-"
        elif gpa >= 2.00:
            letter = "C+"
        elif gpa >= 1.70:
            letter = "C"
        elif gpa >= 1.30:
            letter = "C-"
        elif gpa >= 1.00:
            letter = "D"
        else:
            letter = "F"
        return {
        "gpa": gpa,
        "letter_grade": letter,
        "message": "GPA calculated successfully"
    }
    
    def get_enrolled_course_codes(self):
        return list(self.__enrollments.keys()) 

    def get_grades(self):
        return list(self.__enrollments.values())  

    def get_role(self):
        return "Undergraduate" if isinstance(self,UnderGraduateStudent) else 'Graduate'
    
    def display_info(self):
       courses_info = ", ".join([f"{code}: {grade}" for code, grade in self.__enrollments.items()]) or "No courses enrolled"
       return f"ID: {self.get_id()}, Name: {self.get_name()}, Role: {self.get_role()}, Courses & Grades: {courses_info}"
       

class UnderGraduateStudent(Student):
  
    def get_role(self):
        return "Undergraduate" if isinstance(self,UnderGraduateStudent) else 'Graduate'
    
    def display_info(self):
       info = super().display_info()
       return f"{info}, Current GPA: {self.calculate_gpa()}"

class GraduateStudent(Student):
 
    def get_role(self):
         return "Undergraduate" if isinstance(self,UnderGraduateStudent) else 'Graduate'
    
    def display_info(self):
      info = super().display_info()
      return f"{info}, Gratuate GPA: {self.calculate_gpa()}"
    


 