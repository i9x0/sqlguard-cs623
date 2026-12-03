import psycopg2

def lookup(con, code):
    """Return matching records."""
    db_cursor = get_db().cursor()
    db_cursor.execute("SELECT COUNT(*) FROM courses WHERE id = " + str(code))
    return [dict(r) for r in db_cursor.fetchall()]