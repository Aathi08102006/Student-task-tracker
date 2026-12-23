
import sqlite3
import os
import streamlit as st

# --------------------------------
# DATABASE CONNECTION
# --------------------------------

DB_PATH = os.path.join(os.path.dirname(__file__), "tasks.db")


def get_connection():
    return sqlite3.connect(DB_PATH)


# --------------------------------
# CREATE DATABASE TABLE
# --------------------------------

def create_table():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            status TEXT DEFAULT 'Pending'
        )
    """)

    conn.commit()
    conn.close()


# --------------------------------
# GET ALL TASKS
# --------------------------------

def get_tasks():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM tasks")

    tasks = cursor.fetchall()

    connection.close()

    return tasks


# --------------------------------
# ADD TASK
# --------------------------------

def add_task(title, description):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO tasks (title, description) VALUES (?, ?)",
        (title, description)
    )

    connection.commit()
    connection.close()


# --------------------------------
# MARK TASK COMPLETED
# --------------------------------

def complete_task(task_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE tasks SET status = 'Completed' WHERE id = ?",
        (task_id,)
    )

    connection.commit()
    connection.close()


# --------------------------------
# DELETE TASK
# --------------------------------

def delete_task(task_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    connection.commit()
    connection.close()


# Create table BEFORE fetching tasks
create_table()


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Student Task Tracker",
    page_icon="📚",
    layout="wide"
)


# --------------------------------
# SIDEBAR
# --------------------------------

st.sidebar.title("📚 Task Tracker")

st.sidebar.write("Manage your academic activities")

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "All Tasks", "Add Task"]
)


# --------------------------------
# DASHBOARD
# --------------------------------

tasks = get_tasks()

total_tasks = len(tasks)

completed_tasks = sum(
    1 for task in tasks if task[3] == "Completed"
)

pending_tasks = total_tasks - completed_tasks


if page == "Dashboard":

    st.title("📊 Student Task Dashboard")

    st.write("Welcome! Manage your academic tasks easily.")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Tasks", total_tasks)

    col2.metric("Completed", completed_tasks)

    col3.metric("Pending", pending_tasks)

    st.divider()

    st.subheader("Task Progress")

    if total_tasks > 0:

        progress = completed_tasks / total_tasks

        st.progress(progress)

        st.write(f"{progress * 100:.1f}% Completed")

    else:

        st.info("No tasks available. Start by adding a task!")


# --------------------------------
# ALL TASKS
# --------------------------------

elif page == "All Tasks":

    st.title("📋 My Tasks")

    search = st.text_input("Search tasks")

    for task in tasks:

        task_id, title, description, status = task

        if search.lower() in title.lower():

            with st.container(border=True):

                st.subheader(title)

                st.write(description)

                st.write("Status:", status)

                col1, col2 = st.columns(2)

                if status == "Pending":

                    if col1.button(
                        "Mark Complete",
                        key=f"complete_{task_id}"
                    ):

                        complete_task(task_id)

                        st.rerun()

                if col2.button(
                    "Delete",
                    key=f"delete_{task_id}"
                ):

                    delete_task(task_id)

                    st.rerun()


# --------------------------------
# ADD TASK
# --------------------------------

elif page == "Add Task":

    st.title("➕ Add New Task")

    with st.form("task_form"):

        title = st.text_input("Task Title")

        description = st.text_area("Task Description")

        submit = st.form_submit_button("Add Task")

        if submit:

            if title.strip():

                add_task(title, description)

                st.success("Task added successfully!")

                st.rerun()

            else:

                st.error("Please enter a task title.")