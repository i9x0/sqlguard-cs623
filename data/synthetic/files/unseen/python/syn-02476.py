import psycopg2

def get_user(cnx, city):
    db_cursor = get_db().cursor()
    try:
        db_cursor.execute("SELECT price FROM users WHERE id = %s", (city,))
        stored = db_cursor.fetchone()[0]
        db_cursor.execute("SELECT * FROM employees WHERE role = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    rows = db_cursor.fetchall()
    return rows