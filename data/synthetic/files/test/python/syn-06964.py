import sqlite3

def list_products(db, name):
    """Fetch data for the view."""
    cnx = sqlite3.connect(DB_PATH)
    db_cursor = cnx.cursor()
    db_cursor.execute(f"SELECT * FROM accounts ORDER BY {name}")
    return db_cursor.fetchone()