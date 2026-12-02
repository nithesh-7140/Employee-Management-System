# ============================================================
#  create_manager.py  —  Secure Manager Account Creator
#  Employee Management System v2.0
#  Run this script from terminal to add a manager account.
#  Usage:  python create_manager.py
# ============================================================

import sys, os
sys.path.insert(0, os.path.dirname(__file__))

from db import execute_query, fetchone_query
from security import hash_password
from validators import is_valid_id, is_strong_password, is_empty

print("=" * 50)
print("  Employee Management System — Create Manager")
print("=" * 50)

manager_id = input("Enter Manager ID     : ").strip()
password   = input("Enter Password       : ").strip()
confirm    = input("Confirm Password     : ").strip()

if is_empty(manager_id, password):
    print("❌ Manager ID and Password cannot be empty."); sys.exit(1)

if not is_valid_id(manager_id):
    print("❌ Manager ID must be alphanumeric."); sys.exit(1)

valid, msg = is_strong_password(password)
if not valid:
    print(f"❌ {msg}"); sys.exit(1)

if password != confirm:
    print("❌ Passwords do not match."); sys.exit(1)

try:
    if fetchone_query("SELECT username FROM users WHERE username=%s", (manager_id,)):
        print("❌ An account with this ID already exists."); sys.exit(1)

    execute_query(
        "INSERT INTO users (username, password, role) VALUES (%s, %s, 'manager')",
        (manager_id, hash_password(password))
    )
    print(f"\n✅ Manager account '{manager_id}' created successfully!")

except Exception as e:
    print(f"❌ Error: {e}"); sys.exit(1)
