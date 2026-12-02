# ============================================================
#  gui_system/employee_auth.py  —  Employee Authentication
#  Employee Management System v2.0
# ============================================================

import tkinter as tk
from tkinter import messagebox
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from db import execute_query, fetchone_query
from security import hash_password, verify_password
from validators import is_empty, is_valid_id, is_strong_password

BG       = "#1e2a3a"
FG       = "white"
MUTED    = "#a0b0c0"
FONT_H   = ("Arial", 15, "bold")
FONT_LBL = ("Arial", 10)
FONT_BTN = ("Arial", 10, "bold")


def _styled_entry(parent, show=None):
    e = tk.Entry(parent, font=("Arial", 11), bg="#2c3e50", fg="white",
                 insertbackground="white", relief="flat", bd=6, show=show)
    e.pack(fill="x", padx=40, pady=(2, 10))
    return e


def _label(parent, text, color=None):
    tk.Label(parent, text=text, font=FONT_LBL, bg=BG,
             fg=color or MUTED).pack(anchor="w", padx=42, pady=(6, 0))


def _btn(parent, text, command, color="#2ecc71"):
    tk.Button(parent, text=text, command=command, bg=color, fg="white",
              activebackground=color, font=FONT_BTN, relief="flat",
              bd=0, cursor="hand2", pady=8).pack(fill="x", padx=40, pady=5)


def employee_auth_screen():

    root = tk.Tk()
    root.title("Employee Login")
    root.geometry("460x460")
    root.resizable(False, False)
    root.configure(bg=BG)

    def clear():
        for w in root.winfo_children():
            w.destroy()

    def go_home():
        root.destroy()
        import home
        home.start_home()

    def show_login():
        clear()
        tk.Label(root, text="Employee Login", font=FONT_H, bg=BG, fg=FG).pack(pady=(30, 20))

        _label(root, "Employee ID")
        entry_id = _styled_entry(root)
        _label(root, "Password")
        entry_pass = _styled_entry(root, show="*")

        def do_login():
            emp_id   = entry_id.get().strip()
            password = entry_pass.get()
            if is_empty(emp_id, password):
                messagebox.showwarning("Missing Fields", "Please enter both Employee ID and Password.")
                return
            try:
                row = fetchone_query(
                    "SELECT password FROM users WHERE username=%s AND role='employee'", (emp_id,))
            except Exception as e:
                messagebox.showerror("Database Error", str(e)); return

            if row and verify_password(password, row[0]):
                messagebox.showinfo("Welcome", f"Login successful!  Welcome, {emp_id}")
                root.destroy()
                import gui_system.employee_dashboard as ed
                ed.open_employee_dashboard(emp_id)
            else:
                messagebox.showerror("Login Failed", "Invalid Employee ID or Password.")

        entry_id.bind("<Return>",   lambda e: entry_pass.focus())
        entry_pass.bind("<Return>", lambda e: do_login())

        _btn(root, "Login",                    do_login,    "#2ecc71")
        _btn(root, "New Employee? Sign Up",    show_signup, "#3498db")
        _btn(root, "← Back to Home",           go_home,     "#555e6e")

    def show_signup():
        clear()
        tk.Label(root, text="Employee Sign Up", font=FONT_H, bg=BG, fg=FG).pack(pady=(25, 15))

        _label(root, "Employee ID  (alphanumeric)")
        entry_id = _styled_entry(root)
        _label(root, "Full Name")
        entry_name = _styled_entry(root)
        _label(root, "Department")
        entry_dept = _styled_entry(root)
        _label(root, "Password  (min 6 characters)")
        entry_pass = _styled_entry(root, show="*")

        def do_signup():
            emp_id   = entry_id.get().strip()
            name     = entry_name.get().strip()
            dept     = entry_dept.get().strip()
            password = entry_pass.get()

            if is_empty(emp_id, name, dept, password):
                messagebox.showwarning("Missing Fields", "All fields are required."); return
            if not is_valid_id(emp_id):
                messagebox.showwarning("Invalid ID", "Employee ID must be alphanumeric."); return
            valid_pw, msg = is_strong_password(password)
            if not valid_pw:
                messagebox.showwarning("Weak Password", msg); return
            try:
                if fetchone_query("SELECT username FROM users WHERE username=%s", (emp_id,)):
                    messagebox.showwarning("Already Exists", "An account with this ID already exists."); return
                execute_query("INSERT INTO users (username,password,role) VALUES (%s,%s,'employee')",
                              (emp_id, hash_password(password)))
                execute_query("INSERT INTO employees (emp_id,name,department,salary) VALUES (%s,%s,%s,%s)",
                              (emp_id, name, dept, 0))
                messagebox.showinfo("Success", "Account created! Please log in.")
                show_login()
            except Exception as e:
                messagebox.showerror("Error", str(e))

        entry_id.bind("<Return>",   lambda e: entry_name.focus())
        entry_name.bind("<Return>", lambda e: entry_dept.focus())
        entry_dept.bind("<Return>", lambda e: entry_pass.focus())
        entry_pass.bind("<Return>", lambda e: do_signup())

        _btn(root, "Create Account",           do_signup,  "#2ecc71")
        _btn(root, "Already have an account?", show_login, "#3498db")
        _btn(root, "← Back to Home",           go_home,    "#555e6e")

    show_login()
    root.mainloop()
