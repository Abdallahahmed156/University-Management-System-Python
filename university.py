from studentmanager import StudentManager
from instructormanager import InstructorManager
from coursemanager import CourseManager
class University:
    def __init__(self, name: str):
        self.name = name.strip if name else "My University"
        self.student_manager = StudentManager()
        self.instructor_manager = InstructorManager()
        self.course_manager = CourseManager()

    def add_student(self, student):
        return self.student_manager.add_student(student)

    def edit_student(self, student):
   
        try:
            stu_id =  student.get_id()
            if not stu_id:
                return {"success": False, "message": "No student ID provided"}

            find_result = self.student_manager.find_student(stu_id)
            if not find_result["success"]:
                return {"success": False, "message": f"Student with ID {stu_id} not found"}

       
            update_result = self.student_manager.update_student(stu_id, {
                "stu_name": student.get_name(),
                "type": student.get_role(),
            })

            if update_result["success"]:
                return {"success": True, "message": "Student updated successfully"}
            else:
                return {"success": False, "message": update_result["message"]}

        except Exception as e:
            return {"success": False, "message": f"Error updating student: {str(e)}"}

    def remove_student(self, stu_id):
        return self.student_manager.remove_student(stu_id) 
     
    def find_student(self, stu_id): 
        return self.student_manager.find_student(stu_id) 

    def show_all_students(self):
        return self.student_manager.get_all_students()  
    
    def enroll_student_in_course(self, stu_id , course_id,grade=None):
        return self.student_manager.sign_student_in_course(stu_id,course_id,grade)

    def get_student_courses(self, stu_id):
        return self.student_manager.get_student_courses(stu_id)  

    def remove_student_from_course(self, stu_id, course_id):
        return self.student_manager.remove_student_from_course(stu_id, course_id)  

    def add_instructor(self, instructor):
        return self.instructor_manager.add_instructor(instructor)  
    
    def edit_instructor(self, instructor):
   
        try:
            instu_id =  instructor.get_id()
            if not instu_id:
                return {"success": False, "message": "No instructor ID provided"}

            find_result = self.instructor_manager.find_instructor(instu_id)
            if not find_result["success"]:
                return {"success": False, "message": f"Instructor with ID {instu_id} not found"}

       
            update_result = self.instructor_manager.update_instructor(instu_id, {
                "instu_name": instructor.get_name(),
                "department": instructor.get_department()(),
            })

            if update_result["success"]:
                return {"success": True, "message": "instructor updated successfully"}
            else:
                return {"success": False, "message": update_result["message"]}

        except Exception as e:
            return {"success": False, "message": f"Error updating instructor: {str(e)}"}

    def remove_instructor(self, instu_id):
        return self.instructor_manager.remove_instructor(instu_id) 

    def find_instructor(self, instu_id):
        return self.instructor_manager.find_instructor(instu_id) 

    def show_all_instructors(self):
        return self.instructor_manager.get_all_instructors()  


    def assign_instructor(self,instu_id,course_id):
        return self.instructor_manager.assign_course(instu_id, course_id)


    def get_instructor_courses(self, instu_id):
        return self.instructor_manager.get_courses_of_instructor(instu_id)     

    def add_course(self, course):
        return self.course_manager.add_course(course)
    
    def edit_course(self, cousre):
   
        try:
            course_id =  cousre.get_course_code()
            if not course_id:
                return {"success": False, "message": "No cousre ID provided"}

            find_result = self.course_manager.find_course(course_id)
            if not find_result["success"]:
                return {"success": False, "message": f"cousre with ID {course_id} not found"}

       
            update_result = self.course_manager.update_cousre(course_id, {
                "course_name": cousre.get_course_name(),
                "credits": cousre.get_credits(),
                "instu_id": cousre.get_instructor_id()
            })

            if update_result["success"]:
                return {"success": True, "message": "course data updated successfully"}
            else:
                return {"success": False, "message": update_result["message"]}

        except Exception as e:
            return {"success": False, "message": f"Error updating course: "}

    def remove_course(self, course_id):
        return self.course_manager.remove_course(course_id)

    def find_course(self, course_id):
        return self.course_manager.find_course(course_id)

    def get_all_courses(self):
        return self.course_manager.get_all_courses()        