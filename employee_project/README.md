# 👥 Employee Management System v2.0

A role-based Employee Management System built with Python (Tkinter) and MySQL.  
Features attendance tracking, task management, and a Manager Analytics Dashboard with data visualizations.

---

## 🛠 Tech Stack

| Layer       | Technology                          |
|-------------|-------------------------------------|
| Language    | Python 3.8+                         |
| GUI         | Tkinter (built-in)                  |
| Database    | MySQL (via XAMPP or MySQL Server)   |
| Analytics   | Matplotlib                          |
| Security    | SHA-256 with salt (hashlib)         |

---

## 📁 Project Structure

```
employee_project/
│
├── home.py                  ← Application entry point
├── config.py                ← Database configuration (edit this)
├── db.py                    ← Centralized database connection
├── security.py              ← Password hashing utilities
├── validators.py            ← Input validation helpers
├── create_manager.py        ← Script to create manager accounts
├── setup_db.sql             ← Database & table creation script
├── requirements.txt         ← Python dependencies
│
└── gui_system/
    ├── employee_auth.py     ← Employee login & signup
    ├── manager_auth.py      ← Manager login
    ├── employee_dashboard.py← Employee features
    └── manager_dashboard.py ← Manager features + analytics
```

---

## ⚙️ Setup Instructions

### Step 1 — Install Requirements
```bash
pip install mysql-connector-python matplotlib
```

### Step 2 — Start MySQL (XAMPP or MySQL Server)
Make sure MySQL is running on `localhost`.

### Step 3 — Create the Database
```bash
mysql -u root -p < setup_db.sql
```

### Step 4 — Configure Database (if needed)
Edit `config.py` and update your MySQL password if it is not empty.

### Step 5 — Create a Manager Account
```bash
python create_manager.py
```

### Step 6 — Run the Application
```bash
python home.py
```

---

## 🔐 Security Features

- Passwords are hashed using **SHA-256 with a random salt** — plain-text passwords are never stored.
- Manager accounts can only be created via the `create_manager.py` script — not through the GUI — preventing unauthorised privilege escalation.
- All user inputs are validated before any database operation is performed.

---

## 📊 Manager Dashboard Features

| Feature                | Description                                      |
|------------------------|--------------------------------------------------|
| Employee Details       | View all employees with attendance, task, score  |
| Assign Tasks           | Assign titled tasks with descriptions            |
| Department Analysis    | Bar charts — headcount and avg salary by dept    |
| Task Status Analysis   | Pie + bar chart of task status distribution      |
| Salary Distribution    | Histogram of salary spread across employees      |
| Top Performers         | Ranked leaderboard with medals (🥇🥈🥉)         |
| Salary Update          | Update individual employee salary in real-time   |

---

## 👤 Employee Dashboard Features

- Mark daily attendance (duplicate-proof)
- View all assigned tasks
- Update task status with progress notes
- View completed tasks

---

## 📐 Performance Score Formula

```
Score = (Completed Tasks × 10) + (Attendance Days × 2)
```

---

## 👨‍💻 Developer

**Nithesh A**  
MBA — Business Analytics  
Rohini College of Engineering and Technology, Kanyakumari
