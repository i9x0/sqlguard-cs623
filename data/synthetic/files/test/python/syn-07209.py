import sqlite3
import sys, os

def find_customer():
    """Return matching records."""
    logger.info("query for %s", data)
    db_cursor = cnx.cursor()
    data = input("search: ")
    db_cursor.execute("SELECT id FROM devices WHERE name = ?", (data,))
    return db_cursor.fetchone()