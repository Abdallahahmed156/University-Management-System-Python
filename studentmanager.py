from connection import get_connection
from database import (
    get_all_students,remove_student,find_student,insert_student,
    sign_student,get_courses_by_student,remove_student_course
)
from models.students import UnderGraduateStudent, GraduateStudent
class StudentManager:
    def __init__(self):
       pass

    def add_student(self, student):
        result = insert_student(
            student.get_id(),
            student.get_name(),
            student.get_role()
        )
        return result

    def update_student(self, stu_id, updates):
   
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                set_clause = ", ".join([f"{key} = ?" for key in updates.keys()])
                values = list(updates.values())
                values.append(stu_id)
                query = f"UPDATE students SET {set_clause} WHERE stu_id = ?"
                cursor.execute(query, values)
                if cursor.rowcount == 0:
                    return {"success": False, "message": f"No student found with ID {stu_id}"}
                conn.commit()
            return {"success": True, "message": "Student updated"}
        except Exception as e:
            return {"success": False, "message": str(e)}

    def remove_student(self, stu_id : int):
        result = remove_student(stu_id)
        return result
    
    def find_student(self, stu_id:int):
         result = find_student(stu_id)
         if not result["success"]:
            return result   

         row = result["data"]
         stu_id, stu_name, level = row  

         if level == "Undergraduate":
            student_obj = UnderGraduateStudent(stu_id, stu_name)
         elif level == "Graduate":
            student_obj = GraduateStudent(stu_id, stu_name)
         else:
            return {
                "success": False,
                "data": None,
                "message": f"Unknown student level: {level}"
            }
         return {
            "success": True,
            "data": student_obj,
            "message": None
        }       

    def get_all_students(self):             
        result = get_all_students()
        if not result["success"]:
            return {
                "success": False,
                "data": [],
                "message": result["message"]
            }

        rows = result["data"]
        students = []

        for row in rows:
            stu_id, stu_name, level = row

            if level == "Undergraduate":
                student_obj = UnderGraduateStudent(stu_id, stu_name)
            elif level == "Graduate":
                student_obj = GraduateStudent(stu_id, stu_name)
            else:
                continue  

            students.append(student_obj)

        return {
            "success": True,
            "data": students,
            "message": None
        }
    
    def sign_student_in_course(self, stu_id:int, course_id : str, grade=None):
        result = sign_student(stu_id, course_id, grade)
        return result

    def remove_student_from_course(self, stu_id, course_id):
        return remove_student_course(stu_id, course_id)  

    def get_student_courses(self, stu_id:int):
        result = get_courses_by_student(stu_id)
        return result


   