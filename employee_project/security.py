# ============================================================
#  security.py  —  Password Hashing Utilities
#  Employee Management System
# ============================================================

import hashlib
import os


def hash_password(password: str) -> str:
    """
    Hash a plain-text password using SHA-256 with a salt.
    Returns a string in the format:  salt$hashed_password
    """
    salt = os.urandom(16).hex()
    hashed = hashlib.sha256((salt + password).encode()).hexdigest()
    return f"{salt}${hashed}"


def verify_password(plain_password: str, stored_hash: str) -> bool:
    """
    Verify a plain-text password against a stored salt$hash string.
    Returns True if the password matches, False otherwise.
    """
    try:
        salt, hashed = stored_hash.split("$", 1)
        return hashlib.sha256((salt + plain_password).encode()).hexdigest() == hashed
    except Exception:
        return False
