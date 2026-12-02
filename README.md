# Employee Management System

A desktop HR application built with **Python (Tkinter)** and **MySQL**. It has separate Manager and Employee logins to manage attendance, task assignment, and progress tracking in one place.

## Screenshots

| Home | Manager Dashboard |
|---|---|
| ![Home](prj%20images/IMAGE1.png) | ![Manager Dashboard](prj%20images/IMAGE2.png) |

| Assign Tasks | Employee Dashboard |
|---|---|
| ![Assign Task](prj%20images/IMAGE3.png) | ![Employee Dashboard](prj%20images/IMAGE4.png) |

## Features

**Manager**
- Secure login with a manager account
- View, edit, and delete employee records
- Assign tasks to employees and track their status
- Analytics charts for employees and tasks

**Employee**
- Self-registration and login
- Mark daily attendance
- View assigned tasks and submit progress updates
- View completed tasks

## Tech Stack

- **Language:** Python 3
- **GUI:** Tkinter
- **Database:** MySQL (`mysql-connector-python`)
- **Charts:** Matplotlib
- **Security:** Salted password hashing, input validation

## Project Structure

```
├── employee_project/
│   ├── home.py              # Entry point (role selection)
│   ├── config.py            # Database settings
│   ├── db.py                # Database connection helper
│   ├── security.py          # Password hashing
│   ├── validators.py        # Input validation
│   ├── create_manager.py    # Script to create a manager account
│   ├── setup_db.sql         # Database schema
│   ├── requirements.txt
│   └── gui_system/          # Login and dashboard screens
├── prj images/              # Project screenshots
└── README.md
```

## Getting Started

### 1. Prerequisites
- Python 3.x
- MySQL Server running locally

### 2. Go into the project folder
```bash
cd employee_project
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up the database
```bash
mysql -u root -p < setup_db.sql
```

### 5. Configure the connection
Open `config.py` and set your MySQL password:
```python
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "YOUR_MYSQL_PASSWORD",
    "database": "employee_project"
}
```

### 6. Create a manager account
```bash
python create_manager.py
```

### 7. Run the app
```bash
python home.py
```

## Security Notes

- Passwords are stored as salted hashes, never as plain text.
- Managers are created only through `create_manager.py`, so nobody can self-register as a manager from the app.
- `config.py` in this repository should keep the placeholder password. Never commit your real MySQL password.

## Future Improvements

- Leave request and approval workflow
- Password reset flow
- Export reports to Excel or PDF

## Author

**Nithesh**
MBA (Business Analytics & HR)
