
import sqlite3

DB_NAME = "student_database.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT,
            register_number TEXT,
            department TEXT,
            year TEXT,
            studytime INTEGER,
            failures INTEGER,
            absences INTEGER,
            G1 REAL,
            G2 REAL,
            predicted_grade REAL,
            prediction_date TEXT
        )
    """)

    conn.commit()
    conn.close()


if __name__ == "__main__":
    create_table()
    print("Database Created Successfully!")
