-- Analytical & operational queries for PostgreSQL

-- 1. Pending high-priority tasks sorted by deadline
SELECT id, title, course, due_date, priority
FROM campus_tasks
WHERE is_completed = FALSE
ORDER BY
    CASE priority WHEN 'High' THEN 1 WHEN 'Medium' THEN 2 ELSE 3 END,
    due_date ASC;

-- 2. Task completion summary per course
SELECT
    course,
    COUNT(*) AS total_tasks,
    SUM(CASE WHEN is_completed THEN 1 ELSE 0 END) AS completed_tasks
FROM campus_tasks
GROUP BY course
ORDER BY total_tasks DESC;
