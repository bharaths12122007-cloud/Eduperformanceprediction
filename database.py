
import sqlite3

def create_database():

    conn = sqlite3.connect("student_database.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT,
            register_number TEXT,
            studytime INTEGER,
            failures INTEGER,
            absences INTEGER,
            G1 REAL,
            G2 REAL,
            predicted_grade REAL
        )
    """)

    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_database()
    print("Database Created Successfully!")
