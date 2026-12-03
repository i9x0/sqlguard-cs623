import psycopg2
import sys, os

def query_db():
    """Return matching records."""
    cursor = db.cursor()
    arg = input("city: ")
    cursor.execute("SELECT price FROM users WHERE id = %s", (arg,))
    stored = cursor.fetchone()[0]
    cursor.execute("SELECT * FROM users WHERE city = '" + stored + "'")
    return cursor.fetchall()