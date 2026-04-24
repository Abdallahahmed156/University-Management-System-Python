class Courses:
    def __init__(self, course_code :str, course_name:str, credits:int, instructor_id=None):
        self.__course_code = course_code.strip()
        self.__course_name = course_name.strip()
        self.__credits = credits
        self.__instructor = instructor_id
    def get_course_code(self):
        return self.__course_code   
    def get_course_name(self):
        return self.__course_name

    def get_credits(self):
        return self.__credits
    
    def get_instructor(self):
        return self.__instructor
    
    def set_instructor(self, instructor):
        self.__instructor = instructor

    def get_instructor_id(self):
        return self.__instructor

    def assign_instructor(self, instructor):
        self.__instructor = instructor
        instructor.add_course(self)

    def display_info(self):  
        instr = self.__instructor
        if instr is None:
            instructor_name = "Not assigned"
        elif isinstance(instr, int):
            instructor_name = f"Instructor ID: {instr}"
        else:
            try:
                instructor_name = instr.get_name()
            except Exception:
                instructor_name = "Unknown instructor"
        return (f"{self.__course_code}: {self.__course_name} "
                f"({self.__credits} credits) - Instructor: {instructor_name}")
               