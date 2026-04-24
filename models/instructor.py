from models.person import Person
class Instructor (Person):
    def __init__(self, id :int, name: str ,department : str =None):
        super().__init__(id, name)
        if department is None or not department.strip():
            department = "Not Assigned"
        self.__department = department.strip
        self.__course_codes = set()    
       

    def get_department(self):
        return self.__department

    def get_course(self):
        return list(self.__course_codes)
    
    def get_course_count(self) -> int:
        return len(self.__course_codes)

    def add_course(self, course):
        info = course.get_course_code()
        if info in self.__course_codes:
            print(f"Warning: Course {info} already assigned to instructor {self.get_name()}")
            return
        self.__course_codes.add(info)

    def remove_course(self, course_code):
        if course_code in self.__course_codes:
            self.__course_codes.remove(course_code)
            print(f"Course {course_code} removed from instructor {self.get_name()}")
        else:
            print(f"Course {course_code} not found for instructor {self.get_name()}")    

    def get_role(self):
        return "Instructor" 

    def display_info(self):
        courses = courses = ', '.join(self.__course_codes) or "No courses assigned" 
        return (
            f"{super().display_info()}  "
            f"Department: {self.__department}  "
            f"Role: {self.get_role()}  "
            f"Courses: {courses} ({self.get_course_count()} total)"
        )