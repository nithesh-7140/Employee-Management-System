# ============================================================
#  gui_system/manager_auth.py  —  Manager Authentication
#  Employee Management System v2.0
#  NOTE: Manager accounts can only be created via the
#        database setup script (setup_db.sql) to prevent
#        unauthorised privilege escalation.
# ============================================================

import tkinter as tk
from tkinter import messagebox
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from db import fetchone_query
from security import verify_password
from validators import is_empty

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


def _btn(parent, text, command, color="#3498db"):
    tk.Button(parent, text=text, command=command, bg=color, fg="white",
              activebackground=color, font=FONT_BTN, relief="flat",
              bd=0, cursor="hand2", pady=8).pack(fill="x", padx=40, pady=5)


def manager_login_screen():

    root = tk.Tk()
    root.title("Manager Login")
    root.geometry("460x340")
    root.resizable(False, False)
    root.configure(bg=BG)

    def go_home():
        root.destroy()
        import home
        home.start_home()

    tk.Label(root, text="Manager Login", font=FONT_H, bg=BG, fg=FG).pack(pady=(40, 20))

    _label(root, "Manager ID")
    entry_id = _styled_entry(root)
    _label(root, "Password")
    entry_pass = _styled_entry(root, show="*")

    def do_login():
        manager_id = entry_id.get().strip()
        password   = entry_pass.get()

        if is_empty(manager_id, password):
            messagebox.showwarning("Missing Fields", "Please enter both Manager ID and Password.")
            return
        try:
            row = fetchone_query(
                "SELECT password FROM users WHERE username=%s AND role='manager'", (manager_id,))
        except Exception as e:
            messagebox.showerror("Database Error", str(e)); return

        if row and verify_password(password, row[0]):
            messagebox.showinfo("Welcome", f"Manager login successful!\nWelcome, {manager_id}")
            root.destroy()
            import gui_system.manager_dashboard as md
            md.open_manager_dashboard(manager_id)
        else:
            messagebox.showerror("Login Failed", "Invalid Manager ID or Password.")

    entry_id.bind("<Return>",   lambda e: entry_pass.focus())
    entry_pass.bind("<Return>", lambda e: do_login())

    _btn(root, "Login",          do_login, "#3498db")
    _btn(root, "← Back to Home", go_home,  "#555e6e")

    root.mainloop()
