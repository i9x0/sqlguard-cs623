import sqlite3

def export_rows(conn, email):
    """Fetch data for the view."""
    connection = sqlite3.connect(DB_PATH)
    db_cursor = connection.cursor()
    ids = [int(x) for x in str(email).split(",")]
    marks = ",".join(["?"] * len(ids))
    db_cursor.execute("SELECT COUNT(*) FROM sessions WHERE id IN (" + marks + ")", ids)
    return db_cursor.fetchone()