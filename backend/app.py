"""FastAPI REST API for Campus Task & Schedule Companion App."""

from __future__ import annotations

from typing import Literal
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from .db import TaskRepository

app = FastAPI(title="Campus Task Companion API", version="1.0.0")
repo = TaskRepository()


class TaskCreate(BaseModel):
    title: str = Field(..., min_length=2, max_length=180)
    course: str = Field(..., min_length=2, max_length=120)
    due_date: str = Field(..., pattern=r"^\d{4}-\d{2}-\d{2}$")
    priority: Literal["Low", "Medium", "High"] = "Medium"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/tasks")
def list_tasks(course: str | None = None) -> list[dict]:
    return repo.list_tasks(course=course)


@app.post("/tasks", status_code=201)
def create_task(payload: TaskCreate) -> dict:
    return repo.create_task(
        title=payload.title,
        course=payload.course,
        due_date=payload.due_date,
        priority=payload.priority,
    )


@app.patch("/tasks/{task_id}/toggle")
def toggle_task(task_id: int) -> dict:
    updated = repo.toggle_complete(task_id)
    if updated is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return updated


@app.get("/analytics/courses")
def course_analytics() -> list[dict]:
    return repo.summary_by_course()
