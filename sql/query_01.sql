SELECT
    e.employee_id,
    e.department_id,
    d.department_name,
    e.job_id,
    j.job_title,
    e.salary
FROM hr.employees e
LEFT JOIN hr.departments d
    ON e.department_id = d.department_id
LEFT JOIN hr.jobs j
    ON e.job_id = j.job_id
WHERE e.department_id IS NOT NULL; 