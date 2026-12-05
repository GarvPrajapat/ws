import streamlit as st
import mysql.connector
from mysql.connector import Error


st.set_page_config(page_title="Student Form", page_icon="🎓", layout="centered")
st.title("🎓 Student Registration")
st.write("Enter the student details below.")


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="meow",
        database="school",
    )


with st.form("student_registration"):
    name = st.text_input("Full name", placeholder="e.g. Alex Morgan")
    email = st.text_input("Email address", placeholder="alex@example.com")
    age = st.number_input("Age", min_value=1, max_value=120, step=1, value=18)
    grade = st.selectbox("Grade / year", ["Year 1", "Year 2", "Year 3", "Year 4", "Other"])
    course = st.selectbox("Course or major", ["BCA", "BTech", "MCA", "MTech"])
    submitted = st.form_submit_button("Submit", type="primary", use_container_width=True)

if submitted:
    if not name.strip() or not email.strip():
        st.error("Please enter the student's name and email address.")
    else:
        conn = None
        try:
            conn = get_connection()
            cur = conn.cursor()
            cur.execute(
                """INSERT INTO student (name, gmail, age, `Year`, Course)
                   VALUES (%s, %s, %s, %s, %s)""",
                (name.strip(), email.strip(), age, grade, course),
            )
            conn.commit()
            st.success("Student details saved.")
        except Error as err:
            st.error(f"Could not save student details: {err}")
        finally:
            if conn is not None and conn.is_connected():
                conn.close()

st.divider()
st.header("All students")

if st.button("Refresh student list"):
    st.rerun()

conn = None
try:
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM student ORDER BY name")
    students = cur.fetchall()

    if students:
        st.caption(f"{len(students)} student(s)")
        st.dataframe(students, width="stretch", hide_index=True)
    else:
        st.info("No student records found yet.")
except Error as err:
    st.error(f"Could not load student records: {err}")
finally:
    if conn is not None and conn.is_connected():
        conn.close()
