# ============================================================
#  gui_system/manager_dashboard.py  —  Manager Dashboard
#  Employee Management System v2.0
# ============================================================

import tkinter as tk
from tkinter import messagebox, ttk
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from db import execute_query, fetchone_query
from validators import is_empty, is_valid_salary
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib
matplotlib.use("TkAgg")

BG      = "#1e2a3a"
FG      = "white"
MUTED   = "#a0b0c0"
ACCENT  = "#3498db"
FONT_H  = ("Arial", 15, "bold")
FONT_SH = ("Arial", 12, "bold")
FONT_N  = ("Arial", 10)
FONT_B  = ("Arial", 10, "bold")


def _btn(parent, text, command, color=ACCENT, width=30):
    tk.Button(parent, text=text, command=command, bg=color, fg="white",
              activebackground=color, font=FONT_B, relief="flat",
              bd=0, cursor="hand2", pady=7, width=width).pack(pady=6)


def open_manager_dashboard(manager_id="Manager"):

    root = tk.Tk()
    root.title(f"Manager Dashboard — {manager_id}")
    root.geometry("920x580")
    root.resizable(True, True)
    root.configure(bg=BG)

    def clear():
        for w in root.winfo_children():
            w.destroy()

    # ── MAIN DASHBOARD ──────────────────────────────────────
    def dashboard():
        clear()
        tk.Label(root, text="MANAGER DASHBOARD", font=FONT_H,
                 bg=BG, fg=FG).pack(pady=(25, 5))
        tk.Label(root, text=f"Logged in as: {manager_id}", font=FONT_N,
                 bg=BG, fg=MUTED).pack(pady=(0, 20))

        _btn(root, "👥  View & Manage Employees",   view_employees,      "#3498db")
        _btn(root, "📌  Assign Task to Employee",    assign_task,         "#9b59b6")
        _btn(root, "📊  Department Analysis",        dept_analysis,       "#2ecc71")
        _btn(root, "📈  Task Status Analysis",       task_analysis,       "#1abc9c")
        _btn(root, "💰  Salary Distribution",        salary_distribution, "#f39c12")
        _btn(root, "🏆  Top Performers Report",      top_performers,      "#e67e22")
        _btn(root, "🚪  Logout",                     root.destroy,        "#e74c3c")

    # ── VIEW / MANAGE EMPLOYEES ─────────────────────────────
    def view_employees():
        clear()
        tk.Label(root, text="Employee Details", font=FONT_H, bg=BG, fg=FG).pack(pady=(20, 8))

        frame = tk.Frame(root, bg=BG)
        frame.pack(padx=15, fill="both", expand=True)

        cols = ("Employee ID", "Name", "Dept", "Salary", "Attendance", "Tasks", "Completed", "Score")
        table = ttk.Treeview(frame, columns=cols, show="headings", height=10)
        widths = [100, 120, 100, 80, 90, 70, 90, 70]
        for c, w in zip(cols, widths):
            table.heading(c, text=c, command=lambda _c=c: None)
            table.column(c, width=w, anchor="center")
        table.pack(side="left", fill="both", expand=True)

        sb = ttk.Scrollbar(frame, orient="vertical", command=table.yview)
        sb.pack(side="right", fill="y")
        table.configure(yscrollcommand=sb.set)

        def load_table():
            for row in table.get_children():
                table.delete(row)
            try:
                employees = execute_query("SELECT emp_id,name,department,salary FROM employees", fetch=True)
                data = []
                for emp in employees:
                    eid, name, dept, salary = emp
                    att      = fetchone_query("SELECT COUNT(*) FROM attendance WHERE emp_id=%s", (eid,))[0]
                    tasks    = fetchone_query("SELECT COUNT(*) FROM tasks WHERE emp_id=%s", (eid,))[0]
                    done     = fetchone_query("SELECT COUNT(*) FROM tasks WHERE emp_id=%s AND status='Completed'", (eid,))[0]
                    score    = (done * 10) + (att * 2)
                    data.append((eid, name, dept, salary, att, tasks, done, score))
                data.sort(key=lambda x: x[7], reverse=True)
                for row in data:
                    table.insert("", "end", values=row)
            except Exception as e:
                messagebox.showerror("Error", str(e))

        load_table()

        # Salary update panel
        bottom = tk.Frame(root, bg=BG)
        bottom.pack(pady=8, fill="x", padx=20)

        tk.Label(bottom, text="Update Salary:", font=FONT_B, bg=BG, fg=FG).pack(side="left", padx=5)
        tk.Label(bottom, text="Employee ID", font=FONT_N, bg=BG, fg=MUTED).pack(side="left")
        e_id = tk.Entry(bottom, width=10, font=("Arial",10), bg="#2c3e50", fg="white",
                        insertbackground="white", relief="flat", bd=4)
        e_id.pack(side="left", padx=5)

        tk.Label(bottom, text="New Salary (₹)", font=FONT_N, bg=BG, fg=MUTED).pack(side="left", padx=(10,0))
        e_sal = tk.Entry(bottom, width=10, font=("Arial",10), bg="#2c3e50", fg="white",
                         insertbackground="white", relief="flat", bd=4)
        e_sal.pack(side="left", padx=5)

        def do_update_salary():
            eid = e_id.get().strip()
            sal = e_sal.get().strip()
            if is_empty(eid, sal):
                messagebox.showwarning("Missing Fields", "Enter Employee ID and Salary."); return
            if not is_valid_salary(sal):
                messagebox.showwarning("Invalid Salary", "Salary must be a positive number."); return
            try:
                if not fetchone_query("SELECT emp_id FROM employees WHERE emp_id=%s", (eid,)):
                    messagebox.showwarning("Not Found", "Employee ID not found."); return
                execute_query("UPDATE employees SET salary=%s WHERE emp_id=%s", (int(sal), eid))
                messagebox.showinfo("Success", f"Salary updated for {eid}.")
                load_table()
            except Exception as e:
                messagebox.showerror("Error", str(e))

        tk.Button(bottom, text="Update", command=do_update_salary, bg="#f39c12", fg="white",
                  font=FONT_B, relief="flat", cursor="hand2", padx=10).pack(side="left", padx=5)
        tk.Button(bottom, text="← Back", command=dashboard, bg="#555e6e", fg="white",
                  font=FONT_B, relief="flat", cursor="hand2", padx=10).pack(side="right", padx=5)

    # ── ASSIGN TASK ─────────────────────────────────────────
    def assign_task():
        clear()
        tk.Label(root, text="Assign Task to Employee", font=FONT_H, bg=BG, fg=FG).pack(pady=(30, 20))

        def lbl(t):
            tk.Label(root, text=t, font=FONT_N, bg=BG, fg=MUTED).pack(anchor="w", padx=80, pady=(6,0))
        def entry(w=35):
            e = tk.Entry(root, font=("Arial",11), bg="#2c3e50", fg="white",
                         insertbackground="white", relief="flat", bd=6, width=w)
            e.pack(padx=80, pady=(2,4), anchor="w"); return e

        lbl("Employee ID")
        e_emp   = entry(20)
        lbl("Task Title")
        e_title = entry(40)
        lbl("Task Description")
        e_desc  = entry(50)

        def do_assign():
            eid   = e_emp.get().strip()
            title = e_title.get().strip()
            desc  = e_desc.get().strip()
            if is_empty(eid, title):
                messagebox.showwarning("Missing Fields", "Employee ID and Task Title are required."); return
            try:
                if not fetchone_query("SELECT emp_id FROM employees WHERE emp_id=%s", (eid,)):
                    messagebox.showwarning("Not Found", "Employee ID not found in the system."); return
                execute_query(
                    "INSERT INTO tasks(emp_id,task_title,task_description,status) VALUES(%s,%s,%s,'Assigned')",
                    (eid, title, desc))
                messagebox.showinfo("Success", f"Task '{title}' assigned to {eid}.")
                dashboard()
            except Exception as e:
                messagebox.showerror("Error", str(e))

        e_emp.bind("<Return>",   lambda e: e_title.focus())
        e_title.bind("<Return>", lambda e: e_desc.focus())
        e_desc.bind("<Return>",  lambda e: do_assign())

        _btn(root, "Assign Task", do_assign, "#9b59b6", 28)
        _btn(root, "← Back",      dashboard, "#555e6e", 20)

    # ── DEPARTMENT ANALYSIS ─────────────────────────────────
    def dept_analysis():
        clear()
        tk.Label(root, text="Department Analysis", font=FONT_H, bg=BG, fg=FG).pack(pady=(20, 10))

        try:
            rows = execute_query(
                "SELECT department, COUNT(*), AVG(salary) FROM employees GROUP BY department", fetch=True)
            if not rows:
                messagebox.showinfo("No Data", "No employee data available."); dashboard(); return

            depts  = [r[0] for r in rows]
            counts = [r[1] for r in rows]
            salaries = [round(r[2], 0) for r in rows]

            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
            fig.patch.set_facecolor("#1e2a3a")

            ax1.bar(depts, counts, color=["#3498db","#2ecc71","#9b59b6","#f39c12","#e74c3c"])
            ax1.set_title("Headcount by Department", color="white")
            ax1.set_xlabel("Department", color="white"); ax1.set_ylabel("Employees", color="white")
            ax1.tick_params(colors="white"); ax1.set_facecolor("#253345")
            for spine in ax1.spines.values(): spine.set_edgecolor("#555")

            ax2.bar(depts, salaries, color=["#f39c12","#e67e22","#1abc9c","#e74c3c","#3498db"])
            ax2.set_title("Avg Salary by Department (₹)", color="white")
            ax2.set_xlabel("Department", color="white"); ax2.set_ylabel("Avg Salary (₹)", color="white")
            ax2.tick_params(colors="white"); ax2.set_facecolor("#253345")
            for spine in ax2.spines.values(): spine.set_edgecolor("#555")

            plt.tight_layout()

            canvas = FigureCanvasTkAgg(fig, master=root)
            canvas.draw()
            canvas.get_tk_widget().pack(padx=15, pady=5, fill="both", expand=True)
        except Exception as e:
            messagebox.showerror("Error", str(e))

        _btn(root, "← Back", dashboard, "#555e6e", 20)

    # ── TASK ANALYSIS ───────────────────────────────────────
    def task_analysis():
        clear()
        tk.Label(root, text="Task Status Analysis", font=FONT_H, bg=BG, fg=FG).pack(pady=(20, 10))

        try:
            rows = execute_query("SELECT status, COUNT(*) FROM tasks GROUP BY status", fetch=True)
            if not rows:
                messagebox.showinfo("No Data", "No task data available."); dashboard(); return

            statuses = [r[0] for r in rows]
            counts   = [r[1] for r in rows]
            colors   = ["#3498db","#2ecc71","#e74c3c","#f39c12"]

            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
            fig.patch.set_facecolor("#1e2a3a")

            ax1.pie(counts, labels=statuses, autopct="%1.1f%%", colors=colors,
                    textprops={"color":"white"})
            ax1.set_title("Task Distribution", color="white")
            ax1.set_facecolor("#253345")

            ax2.bar(statuses, counts, color=colors)
            ax2.set_title("Task Count by Status", color="white")
            ax2.set_xlabel("Status", color="white"); ax2.set_ylabel("Count", color="white")
            ax2.tick_params(colors="white"); ax2.set_facecolor("#253345")
            for spine in ax2.spines.values(): spine.set_edgecolor("#555")

            plt.tight_layout()

            canvas = FigureCanvasTkAgg(fig, master=root)
            canvas.draw()
            canvas.get_tk_widget().pack(padx=15, pady=5, fill="both", expand=True)
        except Exception as e:
            messagebox.showerror("Error", str(e))

        _btn(root, "← Back", dashboard, "#555e6e", 20)

    # ── SALARY DISTRIBUTION ─────────────────────────────────
    def salary_distribution():
        clear()
        tk.Label(root, text="Salary Distribution", font=FONT_H, bg=BG, fg=FG).pack(pady=(20, 10))

        try:
            rows = execute_query("SELECT salary FROM employees WHERE salary > 0", fetch=True)
            if not rows:
                messagebox.showinfo("No Data", "No salary data available."); dashboard(); return

            salaries = [r[0] for r in rows]

            fig, ax = plt.subplots(figsize=(9, 4))
            fig.patch.set_facecolor("#1e2a3a")
            ax.hist(salaries, bins=10, color="#3498db", edgecolor="white")
            ax.set_title("Salary Distribution Across Employees", color="white")
            ax.set_xlabel("Salary (₹)", color="white")
            ax.set_ylabel("Number of Employees", color="white")
            ax.tick_params(colors="white")
            ax.set_facecolor("#253345")
            for spine in ax.spines.values(): spine.set_edgecolor("#555")
            plt.tight_layout()

            canvas = FigureCanvasTkAgg(fig, master=root)
            canvas.draw()
            canvas.get_tk_widget().pack(padx=15, pady=5, fill="both", expand=True)
        except Exception as e:
            messagebox.showerror("Error", str(e))

        _btn(root, "← Back", dashboard, "#555e6e", 20)

    # ── TOP PERFORMERS ──────────────────────────────────────
    def top_performers():
        clear()
        tk.Label(root, text="🏆 Top Performers", font=FONT_H, bg=BG, fg=FG).pack(pady=(20, 10))

        frame = tk.Frame(root, bg=BG)
        frame.pack(padx=15, pady=5, fill="both", expand=True)

        cols = ("Rank", "Employee ID", "Name", "Dept", "Attendance", "Tasks Done", "Score")
        table = ttk.Treeview(frame, columns=cols, show="headings", height=12)
        widths = [60, 110, 140, 120, 100, 100, 80]
        for c, w in zip(cols, widths):
            table.heading(c, text=c)
            table.column(c, width=w, anchor="center")
        table.pack(side="left", fill="both", expand=True)

        sb = ttk.Scrollbar(frame, orient="vertical", command=table.yview)
        sb.pack(side="right", fill="y")
        table.configure(yscrollcommand=sb.set)

        try:
            employees = execute_query("SELECT emp_id,name,department FROM employees", fetch=True)
            data = []
            for emp in employees:
                eid, name, dept = emp
                att  = fetchone_query("SELECT COUNT(*) FROM attendance WHERE emp_id=%s", (eid,))[0]
                done = fetchone_query("SELECT COUNT(*) FROM tasks WHERE emp_id=%s AND status='Completed'", (eid,))[0]
                score = (done * 10) + (att * 2)
                data.append((eid, name, dept, att, done, score))
            data.sort(key=lambda x: x[5], reverse=True)
            for rank, row in enumerate(data[:10], 1):
                medal = "🥇" if rank == 1 else ("🥈" if rank == 2 else ("🥉" if rank == 3 else str(rank)))
                table.insert("", "end", values=(medal, row[0], row[1], row[2], row[3], row[4], row[5]))
        except Exception as e:
            messagebox.showerror("Error", str(e))

        _btn(root, "← Back", dashboard, "#555e6e", 20)

    dashboard()
    root.mainloop()
