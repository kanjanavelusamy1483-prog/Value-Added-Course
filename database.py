
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "exammate.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():

    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            day INTEGER,
            subject TEXT,
            topic TEXT,
            start_time TEXT DEFAULT '09:00',
            end_time TEXT DEFAULT '10:00',
            completed INTEGER DEFAULT 0
        )
    """)

    # Add missing columns to an existing database
    columns = [
        row["name"]
        for row in conn.execute("PRAGMA table_info(tasks)").fetchall()
    ]

    if "start_time" not in columns:
        conn.execute(
            "ALTER TABLE tasks ADD COLUMN start_time TEXT DEFAULT '09:00'"
        )

    if "end_time" not in columns:
        conn.execute(
            "ALTER TABLE tasks ADD COLUMN end_time TEXT DEFAULT '10:00'"
        )

    if "completed" not in columns:
        conn.execute(
            "ALTER TABLE tasks ADD COLUMN completed INTEGER DEFAULT 0"
        )

    conn.commit()
    conn.close()


def save_tasks(tasks):

    conn = get_connection()

    # Remove old timetable before saving the new timetable
    conn.execute("DELETE FROM tasks")

    for task in tasks:
        conn.execute("""
            INSERT INTO tasks
            (day, subject, topic, start_time, end_time, completed)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            task["day"],
            task["subject"],
            task["topic"],
            task["start_time"],
            task["end_time"],
            task.get("completed", 0)
        ))

    conn.commit()
    conn.close()


def get_tasks():

    conn = get_connection()

    rows = conn.execute("""
        SELECT * FROM tasks
        ORDER BY day ASC, id ASC
    """).fetchall()

    conn.close()

    return [dict(row) for row in rows]


def toggle_task(task_id):

    conn = get_connection()

    conn.execute("""
        UPDATE tasks
        SET completed = CASE
            WHEN completed = 0 THEN 1
            ELSE 0
        END
        WHERE id = ?
    """, (task_id,))

    conn.commit()
    conn.close()

