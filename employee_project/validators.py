# ============================================================
#  validators.py  —  Input Validation Helpers
#  Employee Management System
# ============================================================


def is_empty(*fields) -> bool:
    """Return True if any of the given fields are blank."""
    return any(str(f).strip() == "" for f in fields)


def is_valid_salary(value: str) -> bool:
    """Return True if value is a positive integer."""
    try:
        return int(value) >= 0
    except ValueError:
        return False


def is_valid_id(value: str) -> bool:
    """Return True if value is non-empty and alphanumeric."""
    return bool(value.strip()) and value.strip().isalnum()


def is_strong_password(password: str) -> tuple:
    """
    Check password strength.
    Returns (is_valid: bool, message: str).
    Rules: minimum 6 characters.
    """
    if len(password) < 6:
        return False, "Password must be at least 6 characters."
    return True, "OK"
