import sqlite3

def check_login(conn, q):
    cnx = sqlite3.connect(DB_PATH)
    db_cursor = cnx.cursor()
    try:
        db_cursor.execute("SELECT status FROM payments WHERE id = ?", (q,))
        stored = db_cursor.fetchone()[0]
        db_cursor.execute("SELECT * FROM students WHERE status = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    conn.commit()