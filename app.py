
import streamlit as st

st.set_page_config(
    page_title="EduPredict AI",
    page_icon="🎓",
    layout="wide"
)

# Hide Streamlit default sidebar navigation
st.markdown("""
<style>
[data-testid="stSidebarNav"] {
    display: none;
}

.stApp {
    background-color: #F4F8FC;
}

.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: 800;
    color: #174C70;
}

.subtitle {
    text-align: center;
    color: #64748b;
    font-size: 18px;
}

div.stButton > button {
    height: 65px;
    width: 100%;
    border-radius: 12px;
    font-size: 18px;
    font-weight: bold;
    background-color: #176B87;
    color: white;
    border: none;
}

div.stButton > button:hover {
    background-color: #269B78;
    color: white;
}
</style>
""", unsafe_allow_html=True)


# Home page
st.markdown(
    '<div class="main-title">🎓 EduPredict AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI-Based Student Performance Prediction System</div>',
    unsafe_allow_html=True
)

st.divider()

st.write("")
st.write("")

st.subheader("Welcome to EduPredict")
st.write("Choose your option to continue.")

col1, col2 = st.columns(2)


with col1:
    st.markdown("### 👨‍🎓 Student")
    st.write("Enter academic details and predict your final mark.")

    if st.button("Student Prediction", key="student"):
        st.switch_page("pages/1_Student_Details.py")


with col2:
    st.markdown("### 📊 Admin")
    st.write("View student information and prediction history.")

    if st.button("Admin Dashboard", key="admin"):
        st.switch_page("pages/2_Admin_Dashboard.py")


st.divider()

st.caption("EduPredict AI | Student Performance Prediction System")
