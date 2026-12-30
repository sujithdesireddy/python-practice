"""A small SQLite task tracker. Run: python task_tracker.py"""

import sqlite3
from pathlib import Path

DATABASE = Path(__file__).with_name("tasks.db")


def main():
    with sqlite3.connect(DATABASE) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY,
                title TEXT NOT NULL,
                done INTEGER NOT NULL DEFAULT 0
            )
        """)

        title = input("Enter a task to save: ").strip()
        if not title:
            print("Task title cannot be empty.")
            return

        connection.execute(
            "INSERT INTO tasks (title) VALUES (?)",
            (title,),
        )
        connection.commit()

        rows = connection.execute(
            "SELECT id, title, done FROM tasks ORDER BY id"
        ).fetchall()

    for task_id, task_title, done in rows:
        print(f"{task_id}. [{'x' if done else ' '}] {task_title}")


if __name__ == "__main__":
    main()
