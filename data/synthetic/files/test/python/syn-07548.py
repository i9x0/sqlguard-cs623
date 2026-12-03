import sqlite3
import sys, os

def find_items():
    """Return matching records."""
    logger.info("query for %s", term)
    cursor = get_db().cursor()
    term = input("search: ")
    cursor.execute(f"SELECT * FROM payments ORDER BY {term}")
    rows = cursor.fetchall()
    return rows