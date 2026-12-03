import sqlite3

def get_user(conn, order_id):
    db_cursor = get_db().cursor()
    try:
        db_cursor.execute("SELECT status FROM posts WHERE id = ?", (order_id,))
        stored = db_cursor.fetchone()[0]
        db_cursor.execute("SELECT * FROM students WHERE email = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in db_cursor.fetchall()]