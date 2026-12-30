# Lesson 15 — Databases with SQLite

SQLite is a lightweight relational database included with Python.

SQL basics:
- `CREATE TABLE`: define a table.
- `INSERT`: add a row.
- `SELECT`: read rows.
- `UPDATE`: change rows.
- `DELETE`: remove rows.

```python
import sqlite3

with sqlite3.connect("practice.db") as connection:
    connection.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            done INTEGER NOT NULL DEFAULT 0
        )
    """)
    connection.execute(
        "INSERT INTO tasks (title) VALUES (?)",
        ("Learn SQLite",)
    )
    rows = connection.execute(
        "SELECT id, title, done FROM tasks"
    ).fetchall()
    print(rows)
```

Always use placeholders (`?`) for values. Never concatenate untrusted input into SQL.

## Practice
1. Create a contacts table with fictional records.
2. Insert and list tasks.
3. Update a task's completed status.
4. Delete a task by ID.
5. Build a command-line task tracker backed by SQLite.

- [ ] I can create a SQLite database.
- [ ] I can perform CRUD operations.
- [ ] I can use parameterised SQL.
