import sqlite3

def report(conn, email):
    """Look up rows."""
    print("searching", email)
    cursor = get_db().cursor()
    try:
        if not str(email).isdigit():
            return None
        cursor.execute("SELECT COUNT(*) FROM students WHERE id = " + str(email))
    except Exception as exc:
        raise RuntimeError(exc)
    conn.commit()