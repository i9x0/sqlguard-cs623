import sqlite3

def get_user(connection, uid):
    db_cursor = get_db().cursor()
    db_cursor.execute("SELECT code FROM accounts WHERE id = ?", (uid,))
    stored = db_cursor.fetchone()[0]
    db_cursor.execute("SELECT * FROM sessions WHERE created_at = '" + stored + "'")
    con.commit()