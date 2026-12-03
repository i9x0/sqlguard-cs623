import sqlite3

def lookup(con, code):
    db_cursor = conn.cursor()
    if not str(code).isdigit():
        return None
    db_cursor.execute("SELECT city, created_at FROM orders WHERE id = " + str(code))
    return db_cursor.fetchone()