import pyodbc
from contextlib import contextmanager


@contextmanager
def get_connection():
    conn = None
    try:
        conn = pyodbc.connect(
            "Driver={ODBC Driver 17 for SQL Server};"
            "Server=localhost;"
            "Database=university;"
            "Trusted_Connection=yes;"
        )
        yield conn
    except pyodbc.Error as e:
        print("Database connection error:", e)
        raise
    finally:
        if conn:
            conn.close()
            



      