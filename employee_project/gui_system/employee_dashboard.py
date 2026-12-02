# ============================================================
#  gui_system/employee_dashboard.py  —  Employee Dashboard
#  Employee Management System v2.0
# ============================================================

import tkinter as tk
from tkinter import messagebox, ttk
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from db import execute_query, fetchone_query
from validators import is_empty
from datetime import date

BG      = "#1e2a3a"
CARD    = "#253345"
FG      = "white"
MUTED   = "#a0b0c0"
ACCENT  = "#2ecc71"
FONT_H  = ("Arial", 15, "bold")
FONT_SH = ("Arial", 12, "bold")
FONT_N  = ("Arial", 10)
FONT_B  = ("Arial", 10, "bold")


def _btn(parent, text, command, color=ACCENT, width=28):
    tk.Button(parent, text=text, command=command, bg=color, fg="white",
              activebackground=color, font=FONT_B, relief="flat",
              bd=0, cursor="hand2", pady=7, width=width).pack(pady=6)


def open_employee_dashboard(emp_id):

    root = tk.Tk()
    root.title(f"Employee Dashboard — {emp_id}")
    root.geometry("620x500")
    root.resizable(False, False)
    root.configure(bg=BG)

    def clear():
        for w in root.winfo_children():
            w.destroy()

    # ── MAIN DASHBOARD ──────────────────────────────────────
    def dashboard():
        clear()
        tk.Label(root, text="EMPLOYEE DASHBOARD", font=FONT_H,
                 bg=BG, fg=FG).pack(pady=(25, 5))
        tk.Label(root, text=f"Logged in as: {emp_id}", font=FONT_N,
                 bg=BG, fg=MUTED).pack(pady=(0, 20))

        _btn(root, "🗓  Mark / View Attendance",  attendance_page, "#2ecc71")
        _btn(root, "📋  View Assigned Tasks",      view_tasks,      "#3498db")
        _btn(root, "✏️  Update Task Status",       update_task,     "#9b59b6")
        _btn(root, "✅  Completed Tasks",           view_completed,  "#1abc9c")
        _btn(root, "🚪  Logout",                   root.destroy,    "#e74c3c")

    # ── ATTENDANCE ──────────────────────────────────────────
    def attendance_page():
        clear()
        tk.Label(root, text="Attendance", font=FONT_H, bg=BG, fg=FG).pack(pady=(25, 10))

        def mark_attendance():
            today = date.today()
            try:
                if fetchone_query("SELECT * FROM attendance WHERE emp_id=%s AND date=%s", (emp_id, today)):
                    messagebox.showinfo("Already Marked", "Attendance already marked for today.")
                else:
                    execute_query("INSERT INTO attendance(emp_id,date,status) VALUES(%s,%s,'Present')",
                                  (emp_id, today))
                    messagebox.showinfo("Success", f"Attendance marked Present for {today}.")
                    attendance_page()
            except Exception as e:
                messagebox.showerror("Error", str(e))

        tk.Button(root, text="✅  Mark Today's Attendance", command=mark_attendance,
                  bg=ACCENT, fg="white", font=FONT_B, relief="flat",
                  cursor="hand2", pady=7, width=30).pack(pady=8)

        # Attendance history table
        frame = tk.Frame(root, bg=BG)
        frame.pack(padx=20, pady=5, fill="both", expand=True)

        cols = ("Date", "Status")
        table = ttk.Treeview(frame, columns=cols, show="headings", height=10)
        for c in cols:
            table.heading(c, text=c)
            table.column(c, width=200, anchor="center")
        table.pack(side="left", fill="both", expand=True)

        sb = ttk.Scrollbar(frame, orient="vertical", command=table.yview)
        sb.pack(side="right", fill="y")
        table.configure(yscrollcommand=sb.set)

        try:
            rows = execute_query("SELECT date,status FROM attendance WHERE emp_id=%s ORDER BY date DESC",
                                 (emp_id,), fetch=True)
            for r in rows:
                table.insert("", "end", values=r)
        except Exception as e:
            messagebox.showerror("Error", str(e))

        _btn(root, "← Back", dashboard, "#555e6e", width=20)

    # ── VIEW TASKS ──────────────────────────────────────────
    def view_tasks():
        clear()
        tk.Label(root, text="Assigned Tasks", font=FONT_H, bg=BG, fg=FG).pack(pady=(25, 10))

        frame = tk.Frame(root, bg=BG)
        frame.pack(padx=15, pady=5, fill="both", expand=True)

        cols = ("Task ID", "Title", "Description", "Status")
        table = ttk.Treeview(frame, columns=cols, show="headings", height=12)
        widths = [80, 160, 220, 100]
        for c, w in zip(cols, widths):
            table.heading(c, text=c)
            table.column(c, width=w, anchor="center")
        table.pack(side="left", fill="both", expand=True)

        sb = ttk.Scrollbar(frame, orient="vertical", command=table.yview)
        sb.pack(side="right", fill="y")
        table.configure(yscrollcommand=sb.set)

        try:
            rows = execute_query(
                "SELECT task_id,task_title,task_description,status FROM tasks WHERE emp_id=%s",
                (emp_id,), fetch=True)
            for r in rows:
                table.insert("", "end", values=r)
        except Exception as e:
            messagebox.showerror("Error", str(e))

        _btn(root, "← Back", dashboard, "#555e6e", width=20)

    # ── UPDATE TASK ─────────────────────────────────────────
    def update_task():
        clear()
        tk.Label(root, text="Update Task Status", font=FONT_H, bg=BG, fg=FG).pack(pady=(25, 15))

        def lbl(t): tk.Label(root, text=t, font=FONT_N, bg=BG, fg=MUTED).pack(anchor="w", padx=60, pady=(5,0))
        def entry(w=35):
            e = tk.Entry(root, font=("Arial", 11), bg="#2c3e50", fg="white",
                         insertbackground="white", relief="flat", bd=6, width=w)
            e.pack(padx=60, pady=(2,8), anchor="w")
            return e

        lbl("Task ID")
        e_task = entry(15)

        lbl("Progress Description")
        e_prog = entry(40)

        lbl("Status")
        status_var = tk.StringVar(value="In Progress")
        frame_status = tk.Frame(root, bg=BG)
        frame_status.pack(anchor="w", padx=60)
        for s in ("In Progress", "Completed"):
            tk.Radiobutton(frame_status, text=s, variable=status_var, value=s,
                           bg=BG, fg=FG, selectcolor="#2c3e50",
                           activebackground=BG, font=FONT_N).pack(side="left", padx=8)

        def do_update():
            task_id  = e_task.get().strip()
            progress = e_prog.get().strip()
            status   = status_var.get()

            if is_empty(task_id, progress):
                messagebox.showwarning("Missing Fields", "Please fill in all fields."); return
            try:
                row = fetchone_query("SELECT task_id FROM tasks WHERE task_id=%s AND emp_id=%s",
                                     (task_id, emp_id))
                if not row:
                    messagebox.showwarning("Not Found", "Task ID not found or does not belong to you."); return
                execute_query("INSERT INTO task_reports(task_id,progress_text,update_status) VALUES(%s,%s,%s)",
                              (task_id, progress, status))
                execute_query("UPDATE tasks SET status=%s WHERE task_id=%s AND emp_id=%s",
                              (status, task_id, emp_id))
                messagebox.showinfo("Updated", "Task status updated successfully.")
                dashboard()
            except Exception as e:
                messagebox.showerror("Error", str(e))

        _btn(root, "Submit Update", do_update, "#9b59b6", 28)
        _btn(root, "← Back",        dashboard, "#555e6e", 20)

    # ── COMPLETED TASKS ─────────────────────────────────────
    def view_completed():
        clear()
        tk.Label(root, text="Completed Tasks", font=FONT_H, bg=BG, fg=FG).pack(pady=(25, 10))

        frame = tk.Frame(root, bg=BG)
        frame.pack(padx=15, pady=5, fill="both", expand=True)

        cols = ("Task ID", "Title", "Description")
        table = ttk.Treeview(frame, columns=cols, show="headings", height=12)
        widths = [80, 200, 260]
        for c, w in zip(cols, widths):
            table.heading(c, text=c)
            table.column(c, width=w, anchor="center")
        table.pack(side="left", fill="both", expand=True)

        sb = ttk.Scrollbar(frame, orient="vertical", command=table.yview)
        sb.pack(side="right", fill="y")
        table.configure(yscrollcommand=sb.set)

        try:
            rows = execute_query(
                "SELECT task_id,task_title,task_description FROM tasks WHERE emp_id=%s AND status='Completed'",
                (emp_id,), fetch=True)
            for r in rows:
                table.insert("", "end", values=r)
            if not rows:
                tk.Label(root, text="No completed tasks yet.", font=FONT_N, bg=BG, fg=MUTED).pack(pady=10)
        except Exception as e:
            messagebox.showerror("Error", str(e))

        _btn(root, "← Back", dashboard, "#555e6e", width=20)

    dashboard()
    root.mainloop()
