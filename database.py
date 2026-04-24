from connection import get_connection
import pyodbc

def validate_id(id_value, name="ID"):
    if not isinstance(id_value, int):
        return False, f"{name} must be an integer numbers , got: {type(id_value).__name__}"
    if id_value <= 0:
        return False, f"{name} must be positive, got: {id_value}"
    return True, None

# -------------------------
# STUDENTS
# -------------------------

def insert_student(stu_id, stu_name, type):
    valid, msg = validate_id(stu_id, "Student ID")
    if not valid:
        return {"success": False, "data": None, "message": msg}

    allowed_types = {"Undergraduate", "Graduate"}
    if type not in allowed_types:
        return {
            "success": False,
            "data": None,
            "message": f"Invalid student type: '{type}'. Allowed: {', '.join(allowed_types)}"
        }
    
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO students (stu_id, stu_name, type) VALUES (?, ?, ?)",
                (stu_id, stu_name, type)
            )
            conn.commit()
        return {"success": True, "data": None, "message": "Student added successfully"}
    
    except pyodbc.IntegrityError as e:
        return {"success": False, "data": None, "message": f"Duplicate student ID or invalid reference: {str(e)}"}
    except pyodbc.Error as e:
        return {"success": False, "data": None, "message": f"Database error: {str(e)}"}
    except Exception as e:
        return {"success": False, "data": None, "message": f"Unexpected error: {str(e)}"}


def remove_student(stu_id):
    valid, msg = validate_id(stu_id, "Student ID")
    if not valid:
        return {"success": False, "data": None, "message": msg}

    try:
        with get_connection() as conn:
            cursor = conn.cursor()

            cursor.execute("DELETE FROM StudentCourses WHERE stu_id = ?", (stu_id,))

            cursor.execute(
                "DELETE FROM students WHERE stu_id = ?",
                (stu_id,)
            )
            if cursor.rowcount == 0:
                return {"success": False, "data": None, "message": f"No student found with ID: {stu_id}"}
            conn.commit()
        return {"success": True, "data": None, "message": "Student removed successfully"}
    
    except pyodbc.Error as e:
        return {"success": False, "data": None, "message": f"Database error while deleting student: {str(e)}"}
    except Exception as e:
        return {"success": False, "data": None, "message": f"Unexpected error: {str(e)}"}


def find_student(stu_id):
    valid, msg = validate_id(stu_id, "Student ID")
    if not valid:
        return {"success": False, "data": None, "message": msg}

    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT * FROM students WHERE stu_id = ?",
                (stu_id,)
            )
            row = cursor.fetchone()
            if row is None:
                return {"success": False, "data": None, "message": f"No student found with ID: {stu_id}"}
            return {"success": True, "data": row, "message": None}
    
    except pyodbc.Error as e:
        return {"success": False, "data": None, "message": f"Database error while finding student: {str(e)}"}
    except Exception as e:
        return {"success": False, "data": None, "message": f"Unexpected error: {str(e)}"}


def get_all_students():
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT stu_id, stu_name, type FROM students")
            rows = cursor.fetchall()
            return {"success": True, "data": rows, "message": None}
    except pyodbc.Error as e:
        return {"success": False, "data": [], "message": f"Database error while fetching students: {str(e)}"}
    except Exception as e:
        return {"success": False, "data": [], "message": f"Unexpected error: {str(e)}"}

# -------------------------
# INSTRUCTORS
# -------------------------

def insert_instructor(instu_id,instu_name,department):
    valid, msg = validate_id(instu_id, "Instructor ID")
    if not valid:
        return {"success": False, "data": None, "message": msg}
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO instructors (instu_id, instu_name, department) VALUES (?, ?, ?)",
                (instu_id, instu_name, department)
            )
            conn.commit()
        return {"success": True, "data": None, "message": "Instructor added successfully"}
    except pyodbc.IntegrityError as e:
        return {"success": False, "data": None, "message": f"Duplicate instructor ID or invalid reference: {str(e)}"}
    except pyodbc.Error as e:
        return {"success": False, "data": None, "message": f"Database error: {str(e)}"}
    except Exception as e:
        return {"success": False, "data": None, "message": f"Unexpected error: {str(e)}"}
    

def remove_instructor(instu_id):
    valid, msg = validate_id(instu_id, "Instructor ID")
    if not valid:
        return {"success": False, "data": None, "message": msg}

    try:
        with get_connection() as conn:
            cursor = conn.cursor()

            cursor.execute(
                "DELETE FROM InstructorCourses WHERE instu_id = ?",
                (instu_id,)
            )

            cursor.execute(
                "DELETE FROM instructors WHERE instu_id = ?",
                (instu_id,)
            )
            if cursor.rowcount == 0:
                return {"success": False, "data": None, "message": f"No Instructor found with ID: {instu_id}"}
            conn.commit()
        return {"success": True, "data": None, "message": "Instructor removed successfully"}
    except pyodbc.Error as e:
        return {"success": False, "data": None, "message":f"Database error while deleting instructor: {str(e)}"}
    except Exception as e:
        return {"success": False, "data": None, "message": f"Unexpected error: {str(e)}"}


def find_instructor(instu_id): 
    valid, msg = validate_id(instu_id, "Instructor ID")
    if not valid:
        return {"success": False, "data": None, "message": msg}
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT * FROM instructors WHERE instu_id = ?",
                (instu_id,)
            )
            row = cursor.fetchone()
            if row is None:
                return {"success": False, "data": None, "message": f"No Instructor found with ID: {instu_id}"}
            return {"success": True, "data": row, "message": None}
    except pyodbc.Error as e:
        return {"success": False, "data": None, "message":f"Database error while finding instructor: {str(e)}"}
    except Exception as e:
        return {"success": False, "data": None, "message": f"Unexpected error: {str(e)}"}   

def get_all_instructors():
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM instructors")
            rows = cursor.fetchall()
        return {"success": True, "data": rows, "message": None}
    except pyodbc.Error as e:
        return {"success": False, "data": [], "message": f"Database error while fetching Instructor: {str(e)}"}
    except Exception as e:
        return {"success": False, "data": [], "message": f"Unexpected error: {str(e)}"}


# -------------------------
# COURSES
# -------------------------


def insert_course(course_id, course_name, credits, instu_id=None):

    if isinstance(instu_id, str) and instu_id.strip() == "":
        instu_id = None


    if instu_id is not None:
        valid, msg = validate_id(instu_id, "Instructor ID")
        if not valid:
            return {"success": False, "data": None, "message": msg}
        
    try:
        with get_connection() as conn:
            cur = conn.cursor()
            cur.execute("SELECT 1 FROM instructors WHERE instu_id = ?", (instu_id,))
            if cur.fetchone() is None:
                return {"success": False, "data": None, "message": "Instructor ID not found."}
    except Exception as e:
        return {"success": False, "data": None, "message": f"DB error while checking instructor: {e}"}


    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO Courses (course_id, course_name, credits, instu_id) VALUES (?, ?, ?, ?)",
                (course_id, course_name, credits, instu_id)
            )
            conn.commit()
        return {"success": True, "data": None, "message": "Course added successfully"}
    except pyodbc.IntegrityError as e:
        return {"success": False, "data": None, "message": f"Duplicate course ID or invalid instructor: {str(e)}"}
    except pyodbc.Error as e:
        return {"success": False, "data": None, "message": f"Database error: {str(e)}"}
    except Exception as e:
        return {"success": False, "data": None, "message": f"Unexpected error: {str(e)}"}
      

def remove_course(course_id):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()

            cursor.execute(
                "DELETE FROM StudentCourses WHERE course_id = ?",
                (course_id,)
            )

            cursor.execute(
                "DELETE FROM courses WHERE course_id = ?",
                (course_id,)
            )
            if cursor.rowcount == 0:
                return {"success": False, "data": None, "message":f"No course found with ID: {course_id}"}
            conn.commit()
        return {"success": True, "data": None, "message": "}Course removed successfully"}
    except pyodbc.Error as e:
        return {"success": False, "data": None, "message":f"Database error while deleting course: {str(e)}"}
    except Exception as e:
        return {"success": False, "data": None, "message": f"Unexpected error: {str(e)}"}

def find_course(course_id):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT * FROM courses WHERE course_id = ?",
                (course_id,)
            )
            row = cursor.fetchone()
            if row is None:
                return {"success": False, "data": None, "message": f"No Course found with ID: {course_id}"}
            return {"success": True, "data": row, "message": None}
    except pyodbc.Error as e:
        return {"success": False, "data": None, "message": f"Database error while finding course: {str(e)}"}
    except Exception as e:
        return {"success": False, "data": None, "message": f"Unexpected error: {str(e)}"}


def get_all_courses():
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM courses")
            rows= cursor.fetchall()
        return {"success": True, "data": rows, "message": None}
    except pyodbc.Error as e:
        return {"success": False, "data": [], "message": f"Database error while fetching students: {str(e)}"}
    except Exception as e:
        return {"success": False, "data": [], "message": f"Unexpected error: {str(e)}"}  

  

# -------------------------
# STUDENTCOURSES
# -------------------------


def sign_student(stu_id, course_id, grade=None):
    valid, msg = validate_id(stu_id, "Student ID")
    if not valid:
        return {"success": False, "data": None, "message": msg}
    if grade is not None:
        if not isinstance(grade, (int, float)) or grade < 0 or grade > 100:
            return False, f"Grade must be between 0 and 100, got {grade}"
    try:
        with get_connection() as conn:
            cursor = conn.cursor()

            cursor.execute(
                "SELECT 1 FROM Courses WHERE course_id = ?",
                (course_id,)
            )
            if not cursor.fetchone():
                return {"success": False, "data": None, "message": f"Course '{course_id}' does not exist"}
            
            
            cursor.execute(
                "INSERT INTO StudentCourses (stu_id, course_id, grade) VALUES (?, ?, ?)",
                (stu_id, course_id, grade)
            )
            conn.commit()
        return {"success": True, "data": None, "message": "Student enrolled successfully"}
    except pyodbc.IntegrityError as e:
        return {"success": False, "data": None, "message": f"Already enrolled or invalid reference: {str(e)}"}
    except pyodbc.Error as e:
        return {"success": False, "data": None, "message": f"Database error during enrollment: {str(e)}"}
    except Exception as e:
        return {"success": False, "data": None, "message": f"Unexpected error: {str(e)}"}
   

def remove_student_course(stu_id, course_id):
    valid, msg = validate_id(stu_id, "Student ID")
    if not valid:
        return {"success": False, "data": None, "message": msg}
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "DELETE FROM StudentCourses WHERE stu_id = ? AND course_id = ?",
                (stu_id, course_id)
            )
            if cursor.rowcount == 0:
                return {"success": False, "data": None, "message":"No enrollment found for this student and course"}
            conn.commit()
        return {"success": True, "data": None, "message": "Student removed from course successfully"}
    except pyodbc.Error as e:
        return {"success": False, "data": None, "message":f"Database error while removing enrollment: {str(e)}"}
    except Exception as e:
        return {"success": False, "data": None, "message": f"Unexpected error: {str(e)}"}


def update_grade(stu_id, course_id, grade):
    valid, msg = validate_id(stu_id, "Student ID")
    if not valid:
        return {"success": False, "data": None, "message": msg}
    
    if grade is not None:
        if not isinstance(grade, (int, float)) or grade < 0 or grade > 100:
           return {"success": False, "data": None, "message": f"Grade must be between 0 and 100, got {grade}"}
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE StudentCourses SET grade = ? WHERE stu_id = ? AND course_id = ?",
                (grade, stu_id, course_id)
            )
            if cursor.rowcount == 0:
                return {"success": False, "data": None, "message": "No enrollment found for this student and course"}
            conn.commit()
        return {"success": True, "data": None, "message": "Grade updated successfully"}
    except pyodbc.Error as e:
        return {"success": False, "data": None, "message": f"Database error while updating grade: {str(e)}"}
    except Exception as e:
        return {"success": False, "data": None, "message": f"Unexpected error: {str(e)}"}


def get_courses_by_student(stu_id):
    valid, msg = validate_id(stu_id, "Student ID")
    if not valid:
        return {"success": False, "data": None, "message": msg}
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT c.course_id, c.course_name, sc.grade
                FROM StudentCourses sc
                JOIN courses c ON sc.course_id = c.course_id
                WHERE sc.stu_id = ?
                """,
                (stu_id,)
            )
            rows = cursor.fetchall()
            return {"success": True, "data": rows, "message": None}
    except pyodbc.Error as e:
        return {"success": False, "data": [], "message": f"Database error while fetching student's courses: {str(e)}"}
    except Exception as e:
        return {"success": False, "data": [], "message": f"Unexpected error: {str(e)}"}  

def get_student_courses():
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT sc.stu_id, s.stu_name, sc.course_id, c.course_name, sc.grade
                FROM StudentCourses sc
                JOIN students s ON sc.stu_id = s.stu_id
                JOIN courses c ON sc.course_id = c.course_id
                """
            )
            rows= cursor.fetchall()
        return {"success": True, "data": rows, "message": None}    
    except pyodbc.Error as e:
        return {"success": False, "data": [], "message": f"Database error while fetching all student courses: {str(e)}"}
    except Exception as e:
        return {"success": False, "data": [], "message": f"Unexpected error: {str(e)}"}  

# -------------------------
# INSTRUCTOR-COURSES 
# -------------------------
def assign_instructor_to_course(instu_id, course_id):
    valid, msg = validate_id(instu_id, "Instructor ID")
    if not valid:
        return {"success": False, "data": None, "message": msg}
  
    try:
        with get_connection() as conn:
            cursor = conn.cursor()

            cursor.execute(
                "SELECT 1 FROM InstructorCourses WHERE instu_id = ? AND course_id = ?",
                (instu_id, course_id)
            )
            if cursor.fetchone():
                return {"success": False, "data": None, "message": "Instructor already assigned to this course"}

            cursor.execute(
                "INSERT INTO InstructorCourses (instu_id, course_id) VALUES (?, ?)",
                (instu_id, course_id)
            )
            conn.commit()
        return {"success": True, "data": None, "message": "Instructor enrolled successfully"}
    except pyodbc.IntegrityError as e:
        return {"success": False, "data": None, "message": f"Already enrolled or invalid reference: {str(e)}"}
    except pyodbc.Error as e:
        return {"success": False, "data": None, "message": f"Database error during enrollment: {str(e)}"}
    except Exception as e:
        return {"success": False, "data": None, "message": f"Unexpected error: {str(e)}"}

def get_courses_by_instructor(instu_id):
    valid, msg = validate_id(instu_id, "Instructor ID")
    if not valid:
        return {"success": False, "data": None, "message": msg}
   
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT c.course_id, c.course_name, c.credits
                FROM InstructorCourses ic
                JOIN courses c ON ic.course_id = c.course_id
                WHERE ic.instu_id = ?
                """,
                (instu_id,)
            )
            row= cursor.fetchall()
        return {"success": True, "data": row, "message": None}    
    except pyodbc.Error as e:
        return {"success": False, "data": None, "message": f"Database error while fetching instructor's courses: {str(e)}"}
    except Exception as e:
        return {"success": False, "data": None, "message": f"Unexpected error: {str(e)}"}


def get_instructors_by_course(course_id):
 
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT i.instu_id, i.instu_name, i.department
                FROM InstructorCourses ic
                JOIN instructors i ON ic.instu_id = i.instu_id
                WHERE ic.course_id = ?
                """,
                (course_id,)
            )
            rows= cursor.fetchall()
        return {"success": True, "data": rows, "message": None}
    except pyodbc.Error as e:
        return {"success": False, "data": [], "message": f"Database error while fetching instructors for course: {str(e)}"}
    except Exception as e:
        return {"success": False, "data": [], "message": f"Unexpected error: {str(e)}"} 


def remove_instructor_course(instu_id, course_id):
    valid, msg = validate_id(instu_id, "Instructor ID")
    if not valid:
        return {"success": False, "data": None, "message": msg}
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "DELETE FROM InstructorCourses WHERE instu_id = ? AND course_id = ?",
                (instu_id, course_id)
            )
            if cursor.rowcount == 0:
                return {"success": False, "data": None, "message": "No assignment found for this instructor and course"}
            conn.commit()
        return {"success": True, "data": None, "message": "instructor removed from course successfully"}
    except pyodbc.Error as e:
       return {"success": False, "data": None, "message": f"Database error while removing assignment: {str(e)}"}
    except Exception as e:
        return {"success": False, "data": None, "message": f"Unexpected error: {str(e)}"}
