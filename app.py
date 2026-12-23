
import sqlite3
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Database initialization
def init_db():

    connection = sqlite3.connect("tasks.db")

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            status TEXT DEFAULT 'Pending'
        )
    """)

    connection.commit()
    connection.close()

    print("Database created successfully!")


# Home page
# Display all tasks
@app.route("/")
def home():

    connection = sqlite3.connect("tasks.db")

    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM tasks")

    tasks = cursor.fetchall()

    connection.close()

    return render_template("index.html", tasks=tasks)



# Add Task

# Mark task as complete
@app.route("/complete/<int:task_id>", methods=["POST"])
def complete_task(task_id):

    connection = sqlite3.connect("tasks.db")

    cursor = connection.cursor()

    cursor.execute(
        "UPDATE tasks SET status = ? WHERE id = ?",
        ("Completed", task_id)
    )

    connection.commit()

    connection.close()

    return redirect("/")


# Delete task
@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):

    connection = sqlite3.connect("tasks.db")

    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    connection.commit()

    connection.close()

    return redirect("/")


@app.route("/add", methods=["POST"])
def add_task():

    title = request.form["title"]
    description = request.form["description"]

    connection = sqlite3.connect("tasks.db")

    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO tasks (title, description) VALUES (?, ?)",
        (title, description)
    )

    connection.commit()
    connection.close()

    return redirect("/")


if __name__ == "__main__":

    init_db()

    app.run(debug=True)
