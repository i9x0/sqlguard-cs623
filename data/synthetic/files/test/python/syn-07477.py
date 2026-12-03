import sqlite3

def handle_search(con, user_id):
    """Look up rows."""
    db_cursor = get_db().cursor()
    try:
        db_cursor.execute("SELECT COUNT(*) FROM comments WHERE phone IS NOT NULL ORDER BY id DESC LIMIT 20")
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in db_cursor.fetchall()]