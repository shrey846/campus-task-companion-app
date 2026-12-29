# Campus Task & Schedule Companion App

A cross-platform student productivity app built with **Flutter**, **Kotlin (Android Studio)**, **FastAPI**, and **PostgreSQL**.

## Architecture
- **Mobile Frontend (`lib/`)**: Material 3 Flutter UI (`HomeScreen`, `CampusTask` model, REST `TaskApiService`).
- **Android Native Bridge (`android/.../MainActivity.kt`)**: Kotlin `MethodChannel` (`com.shrey.campustask/device`) exposing Android device metadata to Flutter.
- **Backend API (`backend/`)**: FastAPI REST service (`/tasks`, `/tasks/{id}/toggle`, `/analytics/courses`) with Pydantic validation.
- **Database (`database/`)**: PostgreSQL schema (`schema.sql`) and analytical SQL queries (`queries.sql`).

## Running Backend & Tests
```bash
pip install -r backend/requirements.txt
uvicorn backend.app:app --reload
pytest
```
