
import streamlit as st
import pandas as pd
import sqlite3

st.set_page_config(
    page_title="EduPredict Admin Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Admin Dashboard")
st.caption("Student Performance and Prediction History")

st.divider()

# Connect to database
conn = sqlite3.connect("student_database.db")

try:
    df = pd.read_sql_query(
        "SELECT * FROM predictions ORDER BY id DESC",
        conn
    )
except Exception as e:
    st.error(f"Database error: {e}")
    conn.close()
    st.stop()

conn.close()

# Check prediction records
if df.empty:
    st.info(
        "No student prediction records found. "
        "First submit a prediction from Student Prediction page."
    )
    st.stop()

# Dashboard statistics
total_students = len(df)
average_mark = df["predicted_grade"].mean()
high_performance = (df["predicted_grade"] >= 15).sum()
need_support = (df["predicted_grade"] < 10).sum()

st.subheader("📈 Academic Statistics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Predictions", total_students)
col2.metric("Average Predicted Mark", round(average_mark, 2))
col3.metric("Higher Performance", int(high_performance))
col4.metric("Need Academic Support", int(need_support))

st.divider()

# Search
st.subheader("🔍 Student Prediction History")

search = st.text_input(
    "Search Student",
    placeholder="Enter student name or register number"
)

# Department filter
if "department" in df.columns:
    departments = ["All"] + sorted(
        df["department"].dropna().unique().tolist()
    )
    selected_department = st.selectbox(
        "Filter by Department",
        departments
    )
else:
    selected_department = "All"

filtered_df = df.copy()

if search:
    filtered_df = filtered_df[
        filtered_df["student_name"].astype(str).str.contains(
            search, case=False, na=False
        )
        |
        filtered_df["register_number"].astype(str).str.contains(
            search, case=False, na=False
        )
    ]

if selected_department != "All":
    filtered_df = filtered_df[
        filtered_df["department"] == selected_department
    ]

# Display student information
display_columns = [
    "student_name",
    "register_number",
    "department",
    "year",
    "G1",
    "G2",
    "predicted_grade",
    "prediction_date"
]

available_columns = [
    col for col in display_columns if col in filtered_df.columns
]

display_df = filtered_df[available_columns].rename(
    columns={
        "student_name": "Student Name",
        "register_number": "Register Number",
        "department": "Department",
        "year": "Year",
        "G1": "1st Internal Mark",
        "G2": "2nd Internal Mark",
        "predicted_grade": "Predicted Final Mark",
        "prediction_date": "Prediction Date"
    }
)

st.write(f"Total matching records: {len(display_df)}")

st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True
)

# Download student history
csv_data = display_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Student History (CSV)",
    data=csv_data,
    file_name="EduPredict_Student_History.csv",
    mime="text/csv"
)

st.divider()

# Charts
st.subheader("📊 Prediction Analysis")

col1, col2 = st.columns(2)

with col1:
    st.write("**Predicted Mark Distribution**")

    st.bar_chart(
        df["predicted_grade"].value_counts().sort_index()
    )

with col2:
    st.write("**Department-wise Predictions**")

    if "department" in df.columns:
        department_count = df["department"].value_counts()
        st.bar_chart(department_count)

st.caption(
    "EduPredict AI | Student Performance Prediction System"
)

st.divider()

st.subheader("👨‍🎓 Individual Student History")

# Select student
student_list = (
    df["register_number"].dropna().astype(str).unique().tolist()
)

selected_student = st.selectbox(
    "Select Register Number",
    student_list
)

# Get selected student's records
student_history = df[
    df["register_number"].astype(str) == selected_student
].sort_values("id", ascending=False)

if not student_history.empty:

    student = student_history.iloc[0]

    st.write("### Student Information")

    col1, col2, col3 = st.columns(3)

    col1.metric("Student Name", student["student_name"])
    col2.metric("Department", student["department"])
    col3.metric("Year", student["year"])

    st.write("### Prediction History")

    history_columns = [
        "prediction_date",
        "G1",
        "G2",
        "predicted_grade"
    ]

    history_display = student_history[history_columns].rename(
        columns={
            "prediction_date": "Prediction Date",
            "G1": "1st Internal Mark",
            "G2": "2nd Internal Mark",
            "predicted_grade": "Predicted Final Mark"
        }
    )

    st.dataframe(
        history_display,
        use_container_width=True,
        hide_index=True
    )

    st.write("### Performance History")

    st.line_chart(
        student_history.sort_values("id").set_index("prediction_date")[
            "predicted_grade"
        ]
    )
