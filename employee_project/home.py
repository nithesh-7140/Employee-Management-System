# ============================================================
#  home.py  —  Application Entry Point / Home Screen
#  Employee Management System v2.0
# ============================================================

import tkinter as tk
from config import APP_TITLE, APP_VERSION


def start_home():

    root = tk.Tk()
    root.title(f"{APP_TITLE} v{APP_VERSION}")
    root.geometry("520x340")
    root.resizable(False, False)
    root.configure(bg="#1e2a3a")

    # ── Header ──────────────────────────────────────────────
    tk.Label(
        root,
        text="👥 Employee Management System",
        font=("Arial", 17, "bold"),
        bg="#1e2a3a",
        fg="white"
    ).pack(pady=(35, 5))

    tk.Label(
        root,
        text=f"Version {APP_VERSION}  •  Select your role to continue",
        font=("Arial", 10),
        bg="#1e2a3a",
        fg="#a0b0c0"
    ).pack(pady=(0, 30))

    # ── Role buttons ────────────────────────────────────────
    btn_style = {
        "width": 22,
        "height": 2,
        "font": ("Arial", 11, "bold"),
        "bd": 0,
        "cursor": "hand2",
        "relief": "flat"
    }

    def open_employee():
        root.destroy()
        import gui_system.employee_auth as employee_auth
        employee_auth.employee_auth_screen()

    def open_manager():
        root.destroy()
        import gui_system.manager_auth as manager_auth
        manager_auth.manager_login_screen()

    tk.Button(
        root,
        text="🧑‍💼  Employee",
        bg="#2ecc71",
        fg="white",
        activebackground="#27ae60",
        command=open_employee,
        **btn_style
    ).pack(pady=8)

    tk.Button(
        root,
        text="📊  Manager",
        bg="#3498db",
        fg="white",
        activebackground="#2980b9",
        command=open_manager,
        **btn_style
    ).pack(pady=8)

    tk.Label(
        root,
        text="© 2026 Employee Management System",
        font=("Arial", 8),
        bg="#1e2a3a",
        fg="#506070"
    ).pack(side="bottom", pady=10)

    root.mainloop()


# ── Launch ──────────────────────────────────────────────────
if __name__ == "__main__":
    start_home()
