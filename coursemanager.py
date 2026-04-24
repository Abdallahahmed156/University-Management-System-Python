from connection import get_connection
from database import(
     insert_course,remove_course,find_course,
     get_all_courses
)
from models.courses import Courses
class CourseManager:
    def __init__(self):
        pass

    def add_course(self,course:Courses):
        
        result = insert_course(
            course.get_course_code(),
            course.get_course_name(),
            course.get_credits(),
            course.get_instructor_id()
        )
       

        return result
    
    def update_cousre(self, course_id, updates):
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                set_clause = ", ".join([f"{key} = ?" for key in updates.keys()])
                values = list(updates.values())
                values.append(course_id)
                query = f"UPDATE courses SET {set_clause} WHERE course_id = ?"
                cursor.execute(query, values)
                if cursor.rowcount == 0:
                    return {"success": False, "message": f"No courses found with ID {course_id}"}
                conn.commit()
            return {"success": True, "message": "Courses updated"}
        except Exception as e:
            return {"success": False, "message": str(e)}

    def remove_course(self,course_id:str):
       result=  remove_course(course_id)
       return result
   
    def find_course(self,course_id):
        result = find_course(course_id)
        if not result["success"]:
            return result

        row = result["data"]

        course_code, course_name, credits = row[0], row[1], row[2]
        instu_id = row[3] if len(row) > 3 else None

        course_obj = Courses(course_code, course_name, credits, instu_id)

        return {
            "success": True,
            "data": course_obj,
            "message": None
        }
        
    def get_all_courses(self):
        result = get_all_courses()
        if not result["success"]:
            return {
                "success": False,
                "data": [],
                "message": result["message"]
            }

        rows = result["data"]
        courses = []

        for row in rows:
            course_code, course_name, credits = row[0], row[1], row[2]
            instu_id = row[3] if len(row) > 3 else None

            course_obj = Courses(course_code, course_name, credits, instu_id)
            courses.append(course_obj)

        return {
            "success": True,
            "data": courses,
            "message": None
        }