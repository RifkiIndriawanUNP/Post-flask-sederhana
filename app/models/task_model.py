
import sqlite3
from flask import current_app


class TaskModel:

    @staticmethod
    def get_connection():
        connection = sqlite3.connect(
            current_app.config["DATABASE"]
        )
        connection.row_factory = sqlite3.Row
        return connection

    @staticmethod
    def initialize():
        connection = TaskModel.get_connection()

        connection.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                is_done INTEGER DEFAULT 0
            )
        """)

        connection.commit()
        connection.close()

    @staticmethod
    def get_all(status_filter="all"):
        connection = TaskModel.get_connection()

        if status_filter == "done":
            tasks = connection.execute(
                "SELECT * FROM tasks WHERE is_done = 1 ORDER BY id DESC"
            ).fetchall()

        elif status_filter == "pending":
            tasks = connection.execute(
                "SELECT * FROM tasks WHERE is_done = 0 ORDER BY id DESC"
            ).fetchall()

        else:
            tasks = connection.execute(
                "SELECT * FROM tasks ORDER BY id DESC"
            ).fetchall()

        connection.close()
        return tasks

    @staticmethod
    def get_by_id(task_id):
        connection = TaskModel.get_connection()

        task = connection.execute(
            "SELECT * FROM tasks WHERE id = ?",
            (task_id,)
        ).fetchone()

        connection.close()
        return task

    @staticmethod
    def create(title: str):
        title = title.strip()

        if not title:
            return False

        connection = TaskModel.get_connection()

        connection.execute(
            "INSERT INTO tasks (title) VALUES (?)",
            (title,)
        )

        connection.commit()
        connection.close()

        return True

    @staticmethod
    def toggle_status(task_id):
        connection = TaskModel.get_connection()

        connection.execute("""
            UPDATE tasks
            SET is_done = CASE
                WHEN is_done = 0 THEN 1
                ELSE 0
            END
            WHERE id = ?
        """, (task_id,))

        connection.commit()
        connection.close()

    @staticmethod
    def delete(task_id):
        connection = TaskModel.get_connection()

        connection.execute(
            "DELETE FROM tasks WHERE id = ?",
            (task_id,)
        )

        connection.commit()
        connection.close()
