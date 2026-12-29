"""Tests for Campus Task Companion backend API and SQL repository."""

from pathlib import Path
from fastapi.testclient import TestClient

from backend.app import app, repo
from backend.db import TaskRepository


def test_repository_crud_and_course_summary(tmp_path: Path) -> None:
    local_repo = TaskRepository(db_path=tmp_path / "tasks.db")
    t1 = local_repo.create_task("PostgreSQL Lab", "DBMS", "2027-01-10", "High")
    t2 = local_repo.create_task("Flutter UI", "Mobile Dev", "2027-01-12", "Medium")
    assert t1["is_completed"] is False

    toggled = local_repo.toggle_complete(t1["id"])
    assert toggled is not None and toggled["is_completed"] is True

    summary = local_repo.summary_by_course()
    assert len(summary) == 2


def test_fastapi_task_routes(tmp_path: Path) -> None:
    app_repo = TaskRepository(db_path=tmp_path / "api_tasks.db")
    # Point shared repo to isolated test db
    repo.db_path = app_repo.db_path

    client = TestClient(app)
    res = client.post(
        "/tasks",
        json={"title": "Kotlin MethodChannel", "course": "Android Studio", "due_date": "2027-01-18", "priority": "High"},
    )
    assert res.status_code == 201
    created = res.json()

    listing = client.get("/tasks")
    assert listing.status_code == 200
    assert any(item["id"] == created["id"] for item in listing.json())

    analytics = client.get("/analytics/courses")
    assert analytics.status_code == 200
    assert analytics.json()[0]["course"] == "Android Studio"
