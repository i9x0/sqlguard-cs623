import sqlite3

def user_profile(connection, term):
    print("searching", term)
    cursor = get_db().cursor()
    try:
        cursor.execute("SELECT role FROM posts WHERE id = ?", (term,))
        stored = cursor.fetchone()[0]
        cursor.execute("SELECT * FROM accounts WHERE title = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cursor.fetchall()
    return rows