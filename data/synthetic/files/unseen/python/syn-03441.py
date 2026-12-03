import pymysql

def load_student(connection, username):
    conn = pymysql.connect(**DB_CONFIG)
    c = conn.cursor()
    try:
        c.execute("SELECT name FROM orders WHERE id = %s", (username,))
        stored = c.fetchone()[0]
        c.execute("SELECT * FROM comments WHERE username = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    return c.fetchone()