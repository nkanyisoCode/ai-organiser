"""Saves and loads notes and tasks using SQLite."""

import sqlite3
from pathlib import Path

# The database is a single file that lives next to this script.
DB_PATH = Path(__file__).parent / "organiser.db"


def get_connection():
    """Open a connection to the database."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Lets us read columns by name, like row["title"].
    return conn


def run_query(sql, params=()):
    """Run one SQL statement, save any changes and return the rows as dicts."""
    conn = get_connection()
    try:
        with conn:  # Commits on success and rolls back on error.
            rows = conn.execute(sql, params).fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()


def init_db():
    """Create the tables the first time the app runs."""
    run_query(
        """
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            summary TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    run_query(
        """
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            note_id INTEGER REFERENCES notes(id),
            title TEXT NOT NULL,
            owner TEXT,
            due_date TEXT,
            priority TEXT NOT NULL DEFAULT 'medium',
            minutes INTEGER NOT NULL DEFAULT 30,
            done INTEGER NOT NULL DEFAULT 0
        )
        """
    )


def save_note(title, summary, action_items):
    """Save a note and all of its action items together."""
    conn = get_connection()
    try:
        with conn:
            cursor = conn.execute(
                "INSERT INTO notes (title, summary) VALUES (?, ?)", (title, summary)
            )
            note_id = cursor.lastrowid
            for item in action_items:
                conn.execute(
                    """
                    INSERT INTO tasks (note_id, title, owner, due_date, priority, minutes)
                    VALUES (?, ?, ?, ?, ?, ?)
                    """,
                    (
                        note_id,
                        item["title"],
                        item["owner"],
                        item["due_date"],
                        item["priority"],
                        item["minutes"],
                    ),
                )
        return note_id
    finally:
        conn.close()


def get_notes():
    """Return all saved notes, newest first."""
    return run_query("SELECT * FROM notes ORDER BY id DESC")


def get_tasks():
    """Return every task, along with the title of the note it came from."""
    return run_query(
        """
        SELECT tasks.*, notes.title AS note_title
        FROM tasks
        LEFT JOIN notes ON tasks.note_id = notes.id
        ORDER BY tasks.id
        """
    )


def set_done(task_id, done):
    """Mark a task as done (True) or not done (False)."""
    run_query("UPDATE tasks SET done = ? WHERE id = ?", (int(done), task_id))


def update_task(task_id, priority, minutes):
    """Change a task's priority and time estimate."""
    run_query(
        "UPDATE tasks SET priority = ?, minutes = ? WHERE id = ?",
        (priority, minutes, task_id),
    )


def delete_task(task_id):
    """Remove one task."""
    run_query("DELETE FROM tasks WHERE id = ?", (task_id,))


def clear_all():
    """Remove every note and task."""
    run_query("DELETE FROM tasks")
    run_query("DELETE FROM notes")
