-- ============================================================
--  setup_db.sql  —  Database Setup Script
--  Employee Management System v2.0
--  Run this ONCE before starting the application.
--  Command:  mysql -u root -p < setup_db.sql
-- ============================================================

CREATE DATABASE IF NOT EXISTS employee_project;
USE employee_project;

-- Users table (stores hashed passwords)
CREATE TABLE IF NOT EXISTS users (
    id       INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50)  NOT NULL UNIQUE,
    password VARCHAR(200) NOT NULL,   -- SHA-256 salt$hash
    role     ENUM('employee','manager') NOT NULL
);

-- Employees table
CREATE TABLE IF NOT EXISTS employees (
    emp_id     VARCHAR(50)    PRIMARY KEY,
    name       VARCHAR(100)   NOT NULL,
    department VARCHAR(100)   NOT NULL,
    salary     DECIMAL(10,2)  DEFAULT 0
);

-- Attendance table
CREATE TABLE IF NOT EXISTS attendance (
    id      INT AUTO_INCREMENT PRIMARY KEY,
    emp_id  VARCHAR(50) NOT NULL,
    date    DATE        NOT NULL,
    status  VARCHAR(20) DEFAULT 'Present',
    UNIQUE KEY uq_emp_date (emp_id, date),
    FOREIGN KEY (emp_id) REFERENCES employees(emp_id) ON DELETE CASCADE
);

-- Tasks table
CREATE TABLE IF NOT EXISTS tasks (
    task_id          INT AUTO_INCREMENT PRIMARY KEY,
    emp_id           VARCHAR(50)  NOT NULL,
    task_title       VARCHAR(200) NOT NULL,
    task_description TEXT,
    status           VARCHAR(50)  DEFAULT 'Assigned',
    created_at       TIMESTAMP    DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (emp_id) REFERENCES employees(emp_id) ON DELETE CASCADE
);

-- Task reports table
CREATE TABLE IF NOT EXISTS task_reports (
    report_id     INT AUTO_INCREMENT PRIMARY KEY,
    task_id       INT          NOT NULL,
    progress_text TEXT,
    update_status VARCHAR(50),
    updated_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (task_id) REFERENCES tasks(task_id) ON DELETE CASCADE
);

-- ============================================================
--  IMPORTANT: Use create_manager.py to create manager accounts.
--  DO NOT insert manager passwords manually — they must be hashed.
-- ============================================================

SELECT 'Database setup complete!' AS Status;
