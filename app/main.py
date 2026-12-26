import os
import sqlite3
from contextlib import closing
from typing import Optional

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field


class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str = Field(default="", max_length=2000)


class TaskUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=2000)
    completed: Optional[bool] = None


def create_app(db_path: Optional[str] = None) -> FastAPI:
    database = db_path or os.getenv("DB_PATH", "/data/tasks.db")
    app = FastAPI(
        title="Task Manager API",
        description="A demo API with automated tests and a Docker-based CI/CD pipeline.",
        version="1.0.0",
    )

    def connect():
        # Ensure the parent directory exists for persistent Docker volumes.
        parent = os.path.dirname(os.path.abspath(database))
        os.makedirs(parent, exist_ok=True)
        conn = sqlite3.connect(database)
        conn.row_factory = sqlite3.Row
        return conn

    def initialize():
        with closing(connect()) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    description TEXT NOT NULL DEFAULT '',
                    completed INTEGER NOT NULL DEFAULT 0
                )
            """)
            conn.commit()

    initialize()

    @app.get("/health", tags=["system"])
    def health():
        return {"status": "healthy"}

    @app.post("/tasks", status_code=status.HTTP_201_CREATED, tags=["tasks"])
    def create_task(task: TaskCreate):
        with closing(connect()) as conn:
            cursor = conn.execute(
                "INSERT INTO tasks (title, description) VALUES (?, ?)",
                (task.title, task.description),
            )
            conn.commit()
            row = conn.execute("SELECT * FROM tasks WHERE id = ?", (cursor.lastrowid,)).fetchone()
            return dict(row)

    @app.get("/tasks", tags=["tasks"])
    def list_tasks():
        with closing(connect()) as conn:
            rows = conn.execute("SELECT * FROM tasks ORDER BY id").fetchall()
            return [dict(row) for row in rows]

    @app.get("/tasks/{task_id}", tags=["tasks"])
    def get_task(task_id: int):
        with closing(connect()) as conn:
            row = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
            if row is None:
                raise HTTPException(status_code=404, detail="Task not found")
            return dict(row)

    @app.patch("/tasks/{task_id}", tags=["tasks"])
    def update_task(task_id: int, update: TaskUpdate):
        changes = update.model_dump(exclude_unset=True)
        if not changes:
            raise HTTPException(status_code=400, detail="No update fields provided")
        if "completed" in changes:
            changes["completed"] = int(changes["completed"])

        with closing(connect()) as conn:
            existing = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
            if existing is None:
                raise HTTPException(status_code=404, detail="Task not found")

            allowed = {"title", "description", "completed"}
            assignments = ", ".join(f"{key} = ?" for key in changes if key in allowed)
            values = [value for key, value in changes.items() if key in allowed]
            conn.execute(
                f"UPDATE tasks SET {assignments} WHERE id = ?",
                (*values, task_id),
            )
            conn.commit()
            row = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
            return dict(row)

    @app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["tasks"])
    def delete_task(task_id: int):
        with closing(connect()) as conn:
            cursor = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
            conn.commit()
            if cursor.rowcount == 0:
                raise HTTPException(status_code=404, detail="Task not found")
        return None

    return app


app = create_app()
