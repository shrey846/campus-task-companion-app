"""SQL persistence layer supporting SQLite locally and PostgreSQL-compatible SQL."""

from __future__ import annotations

from pathlib import Path
import sqlite3
from typing import Any


SQLITE_SCHEMA = """
CREATE TABLE IF NOT EXISTS campus_tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    course TEXT NOT NULL,
    due_date TEXT NOT NULL,
    priority TEXT NOT NULL DEFAULT 'Medium' CHECK (priority IN ('Low', 'Medium', 'High')),
    is_completed INTEGER NOT NULL DEFAULT 0
);
"""


class TaskRepository:
    """Data access layer for campus tasks."""

    def __init__(self, db_path: Path = Path("data/campus_tasks.db")) -> None:
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as conn:
            conn.executescript(SQLITE_SCHEMA)
            conn.commit()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def list_tasks(self, course: str | None = None) -> list[dict[str, Any]]:
        with self._connect() as conn:
            if course:
                rows = conn.execute(
                    "SELECT id, title, course, due_date, priority, is_completed FROM campus_tasks WHERE course = ? ORDER BY due_date ASC",
                    (course,),
                ).fetchall()
            else:
                rows = conn.execute(
                    "SELECT id, title, course, due_date, priority, is_completed FROM campus_tasks ORDER BY due_date ASC"
                ).fetchall()
        return [
            {
                "id": r["id"],
                "title": r["title"],
                "course": r["course"],
                "due_date": r["due_date"],
                "priority": r["priority"],
                "is_completed": bool(r["is_completed"]),
            }
            for r in rows
        ]

    def create_task(self, title: str, course: str, due_date: str, priority: str = "Medium") -> dict[str, Any]:
        with self._connect() as conn:
            cur = conn.execute(
                "INSERT INTO campus_tasks (title, course, due_date, priority, is_completed) VALUES (?, ?, ?, ?, 0)",
                (title, course, due_date, priority),
            )
            conn.commit()
            task_id = cur.lastrowid
        return {
            "id": task_id,
            "title": title,
            "course": course,
            "due_date": due_date,
            "priority": priority,
            "is_completed": False,
        }

    def toggle_complete(self, task_id: int) -> dict[str, Any] | None:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT id, title, course, due_date, priority, is_completed FROM campus_tasks WHERE id = ?",
                (task_id,),
            ).fetchone()
            if row is None:
                return None
            new_state = 0 if row["is_completed"] else 1
            conn.execute("UPDATE campus_tasks SET is_completed = ? WHERE id = ?", (new_state, task_id))
            conn.commit()
        return {
            "id": row["id"],
            "title": row["title"],
            "course": row["course"],
            "due_date": row["due_date"],
            "priority": row["priority"],
            "is_completed": bool(new_state),
        }

    def summary_by_course(self) -> list[dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT course, COUNT(*) AS total_tasks, SUM(is_completed) AS completed_tasks
                FROM campus_tasks
                GROUP BY course
                ORDER BY total_tasks DESC
                """
            ).fetchall()
        return [
            {
                "course": r["course"],
                "total_tasks": int(r["total_tasks"]),
                "completed_tasks": int(r["completed_tasks"] or 0),
            }
            for r in rows
        ]
