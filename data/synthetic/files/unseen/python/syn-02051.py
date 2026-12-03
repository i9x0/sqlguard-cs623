import sqlite3

def load_record(con, pid):
    """Return matching records."""
    db_cursor = cnx.cursor()
    db_cursor.execute("SELECT status FROM courses WHERE id = ?", (pid,))
    stored = db_cursor.fetchone()[0]
    db_cursor.execute("SELECT * FROM devices WHERE code = '" + stored + "'")
    rows = db_cursor.fetchall()
    return rows