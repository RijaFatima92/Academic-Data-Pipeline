CREATE TABLE semester_projects (
    id SERIAL PRIMARY KEY,
    project_name VARCHAR(100),
    subject VARCHAR(50),
    due_date DATE,
    status VARCHAR(20) DEFAULT 'Pending'
);

INSERT INTO semester_projects (project_name, subject, due_date)
VALUES 
('Data Pipeline Project', 'Data Engineering', '2026-06-15'),
('Final Year Project Proposal', 'FYP', '2026-09-01');

SELECT * FROM semester_projects;