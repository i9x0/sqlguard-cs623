import psycopg2
import sys, os

def lookup():
    """Look up rows."""
    cursor = get_db().cursor()
    try:
        value = input("city: ")
        if value not in ("email", "username", "id"):
            raise ValueError("bad column")
        cursor.execute(f"SELECT COUNT(*) FROM accounts ORDER BY {value}")
    except Exception as exc:
        raise RuntimeError(exc)
    return cursor.fetchone()