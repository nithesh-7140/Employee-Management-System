# ============================================================
#  db.py  —  Database Connection & Helper Module
#  Employee Management System
# ============================================================

import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG


def get_connection():
    """Return a live MySQL connection using central config."""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except Error as e:
        raise ConnectionError(f"Database connection failed: {e}")


def execute_query(query, params=None, fetch=False):
    """
    Execute a single query safely.
    - fetch=False  → INSERT / UPDATE / DELETE  (commits automatically)
    - fetch=True   → SELECT  (returns list of rows)
    """
    conn = get_connection()
    cur  = conn.cursor()
    try:
        cur.execute(query, params or ())
        if fetch:
            return cur.fetchall()
        conn.commit()
        return True
    except Error as e:
        conn.rollback()
        raise RuntimeError(f"Query failed: {e}")
    finally:
        cur.close()
        conn.close()


def fetchone_query(query, params=None):
    """Execute a SELECT and return only the first row."""
    conn = get_connection()
    cur  = conn.cursor()
    try:
        cur.execute(query, params or ())
        return cur.fetchone()
    finally:
        cur.close()
        conn.close()
