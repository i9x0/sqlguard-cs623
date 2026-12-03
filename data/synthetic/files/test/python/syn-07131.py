import sqlite3

def query_db(connection, category):
    """Look up rows."""
    c = get_db().cursor()
    TABLE = "users"
    c.execute("SELECT * FROM " + TABLE + " WHERE id = ?", (1,))
    return [dict(r) for r in c.fetchall()]