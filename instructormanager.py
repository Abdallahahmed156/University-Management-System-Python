from connection import get_connection
from database import(
     insert_instructor,remove_instructor,find_instructor,
     get_all_instructors,assign_instructor_to_course,
     get_courses_by_instructor
    )
from models.instructor import Instructor
class InstructorManager:

    def __init__(self):
        pass

    def add_instructor(self, instructor : Instructor):
        result = insert_instructor(
            instructor.get_id(),
            instructor.get_name(),
            instructor.get_department()()
        )
        return result
    
    def update_instructor(self, instu_id, updates):
   
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                set_clause = ", ".join([f"{key} = ?" for key in updates.keys()])
                values = list(updates.values())
                values.append(instu_id)
                query = f"UPDATE instructors SET {set_clause} WHERE instu_id = ?"
                cursor.execute(query, values)
                if cursor.rowcount == 0:
                    return {"success": False, "message": f"No instructor found with ID {instu_id}"}
                conn.commit()
            return {"success": True, "message": "Instructor updated"}
        except Exception as e:
            return {"success": False, "message": str(e)}

    def remove_instructor(self, instu_id:int):
        result = remove_instructor(instu_id)
        return result

    def find_instructor(self, instu_id:int):
        result = find_instructor(instu_id)
        if not result["success"]:
            return result  

        row = result["data"]
        instu_id, instu_name, department = row

        instructor_obj = Instructor(instu_id, instu_name, department)

        return {
            "success": True,
            "data": instructor_obj,
            "message": None
        }
 
    def get_all_instructors(self):
        result = get_all_instructors()
        if not result["success"]:
            return {
                "success": False,
                "data": [],
                "message": result["message"]
            }

        rows = result["data"]
        instructors = []

        for row in rows:
            instu_id, instu_name, department = row
            instructor_obj = Instructor(instu_id, instu_name, department)
            instructors.append(instructor_obj)

        return {
            "success": True,
            "data": instructors,
            "message": None
        }
    
    def assign_course(self, instu_id:int, course_id:str):
        result = assign_instructor_to_course(instu_id, course_id)
        return result

    def get_courses_of_instructor(self, instu_id:int):
        result = get_courses_by_instructor(instu_id) 
        return result   