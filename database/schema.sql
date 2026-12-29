-- PostgreSQL Schema for Campus Task & Schedule Companion

CREATE TABLE IF NOT EXISTS courses (
    course_id SERIAL PRIMARY KEY,
    course_code VARCHAR(24) NOT NULL UNIQUE,
    course_name VARCHAR(120) NOT NULL,
    instructor VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS campus_tasks (
    id SERIAL PRIMARY KEY,
    title VARCHAR(180) NOT NULL,
    course VARCHAR(120) NOT NULL,
    due_date DATE NOT NULL,
    priority VARCHAR(16) NOT NULL DEFAULT 'Medium' CHECK (priority IN ('Low', 'Medium', 'High')),
    is_completed BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_campus_tasks_due_date ON campus_tasks (due_date);
CREATE INDEX IF NOT EXISTS idx_campus_tasks_course ON campus_tasks (course);
