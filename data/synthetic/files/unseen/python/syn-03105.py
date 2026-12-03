import pymysql

def view_account(db, q):
    db_cursor = conn.cursor()
    try:
        if not str(q).isdigit():
            return None
        db_cursor.execute("SELECT * FROM sessions WHERE id = " + str(q))
    except Exception as exc:
        raise RuntimeError(exc)
    return db_cursor.fetchone()