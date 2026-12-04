
from backend.database import get_connection, create_table


def save_student_prediction(
    name, register_number, department, year,
    studytime, failures, absences, g1, g2, prediction
):

    create_table()

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO predictions (
            student_name, register_number, department, year,
            studytime, failures, absences, G1, G2,
            predicted_grade, prediction_date
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, datetime('now', 'localtime'))
    """, (
        name, register_number, department, year,
        studytime, failures, absences, g1, g2, prediction
    ))

    conn.commit()
    conn.close()


def get_all_students():

    create_table()

    conn = get_connection()

    import pandas as pd

    df = pd.read_sql_query(
        "SELECT * FROM predictions ORDER BY id DESC",
        conn
    )

    conn.close()

    return df


def get_student_history(register_number):

    create_table()

    conn = get_connection()

    import pandas as pd

    df = pd.read_sql_query(
        "SELECT * FROM predictions WHERE register_number = ? ORDER BY id DESC",
        conn,
        params=(register_number,)
    )

    conn.close()

    return df
