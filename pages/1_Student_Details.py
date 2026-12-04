
import streamlit as st
import pandas as pd
import joblib
import sqlite3
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="EduPredict AI",
    page_icon="🎓",
    layout="wide"
)

# Load trained AI model
model = joblib.load("models/model.pkl")

# Database connection and table creation
conn = sqlite3.connect("student_database.db")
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
    prediction_date TEXT,
    mark_scale INTEGER DEFAULT 100
)
""")

# Add missing columns to an existing database
cursor.execute("PRAGMA table_info(predictions)")
existing_columns = [column[1] for column in cursor.fetchall()]

new_columns = {
    "department": "TEXT",
    "year": "TEXT",
    "prediction_date": "TEXT",
    "mark_scale": "INTEGER DEFAULT 20"
}

for column, datatype in new_columns.items():
    if column not in existing_columns:
        cursor.execute(
            f"ALTER TABLE predictions ADD COLUMN {column} {datatype}"
        )

# Convert old 20-mark records to 100-mark records once
cursor.execute("""
UPDATE predictions
SET
    G1 = G1 * 5,
    G2 = G2 * 5,
    predicted_grade = predicted_grade * 5,
    mark_scale = 100
WHERE mark_scale = 20
""")

conn.commit()
conn.close()


# Custom CSS
st.markdown("""
<style>
.stApp {
    background-color: #F4F8FC;
}

.main-title {
    font-size: 36px;
    font-weight: 800;
    color: #174C70;
}

.subtitle {
    color: #64748b;
    font-size: 16px;
}

div.stButton > button {
    background: linear-gradient(90deg, #176B87, #269B78);
    color: white;
    border-radius: 10px;
    height: 48px;
    font-weight: bold;
    width: 100%;
    border: none;
}
</style>
""", unsafe_allow_html=True)


# Application heading
st.markdown(
    '<div class="main-title">🎓 EduPredict AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI-Based Student Performance Prediction System</div>',
    unsafe_allow_html=True
)

st.divider()

st.info(
    "Enter your student and academic details to predict your final mark."
)


# Student Information
st.subheader("👨‍🎓 Student Information")

with st.form("student_prediction_form"):

    col1, col2 = st.columns(2)

    with col1:
        student_name = st.text_input(
            "Student Name",
            placeholder="Enter your name"
        )

        register_number = st.text_input(
            "Register Number",
            placeholder="Enter register number"
        )

    with col2:
        department = st.selectbox(
            "Department",
            ["AI & DS", "CSE", "ECE", "IT", "EEE", "MECH", "CIVIL"]
        )

        year = st.selectbox(
            "Year of Study",
            ["1st Year", "2nd Year", "3rd Year", "4th Year"]
        )

    st.divider()

    # Academic Information
    st.subheader("📚 Academic Information")

    col1, col2 = st.columns(2)

    with col1:
        studytime = st.selectbox(
            "Weekly Study Time",
            options=[1, 2, 3, 4],
            format_func=lambda x: {
                1: "Less than 2 hours",
                2: "2–5 hours",
                3: "5–10 hours",
                4: "More than 10 hours"
            }[x]
        )

        failures = st.selectbox(
            "Previous Class Failures",
            options=[0, 1, 2, 3]
        )

        absences = st.slider(
            "Number of Absences",
            0, 93, 5
        )

    with col2:
        g1 = st.slider(
            "1st Internal Mark",
            0, 100, 50
        )

        g2 = st.slider(
            "2nd Internal Mark",
            0, 100, 60
        )

    st.divider()

    submit = st.form_submit_button(
        "🚀 Predict My Performance",
        use_container_width=True
    )


# Prediction
if submit:

    if not student_name.strip() or not register_number.strip():
        st.error("Please enter Student Name and Register Number.")

    else:
        try:
            # Convert internal marks from 100 scale to 20 scale
            input_data = pd.DataFrame([{
                "studytime": studytime,
                "failures": failures,
                "absences": absences,
                "G1": g1 / 5,
                "G2": g2 / 5
            }])

            # AI prediction (0-20 scale)
            prediction = float(model.predict(input_data)[0])

            # Convert final prediction to 100 scale
            prediction = prediction * 5

            prediction = max(0, min(100, prediction))
            prediction = round(prediction, 2)

            prediction_date = datetime.now().strftime(
                "%d-%m-%Y %I:%M:%S %p"
            )

            # Save student information
            conn = sqlite3.connect("student_database.db")
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO predictions (
                    student_name,
                    register_number,
                    department,
                    year,
                    studytime,
                    failures,
                    absences,
                    G1,
                    G2,
                    predicted_grade,
                    prediction_date,
                    mark_scale
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                student_name.strip(),
                register_number.strip(),
                department,
                year,
                studytime,
                failures,
                absences,
                g1,
                g2,
                prediction,
                prediction_date,
                100
            ))

            conn.commit()
            conn.close()

            # Display prediction result
            st.success(
                "Prediction completed and student details saved successfully!"
            )

            st.divider()

            st.subheader("📊 AI Prediction Result")

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Predicted Final Mark",
                    f"{prediction} / 100"
                )

            with col2:
                if prediction >= 75:
                    level = "Higher Performance"
                elif prediction >= 50:
                    level = "Moderate Performance"
                else:
                    level = "Needs Academic Support"

                st.metric(
                    "Performance Indicator",
                    level
                )

            st.progress(prediction / 100)

            st.subheader("💡 Academic Suggestion")

            if prediction >= 75:
                st.success(
                    "Good predicted performance! Continue your consistent study habits."
                )

            elif prediction >= 50:
                st.info(
                    "Improve your study routine and practice previous examination questions."
                )

            else:
                st.warning(
                    "Consider additional study support, regular practice and teacher guidance."
                )

            st.caption(
                "Note: This is an AI-based estimate, not a guaranteed final examination mark."
            )

        except Exception as e:
            st.error(f"An error occurred: {e}")