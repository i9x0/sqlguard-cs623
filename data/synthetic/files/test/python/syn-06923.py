import sqlite3

def search(connection, username):
    logger.info("query for %s", username)
    cur = get_db().cursor()
    TABLE = "tickets"
    cur.execute("SELECT * FROM " + TABLE + " WHERE id = ?", (1,))
    return [dict(r) for r in cur.fetchall()]