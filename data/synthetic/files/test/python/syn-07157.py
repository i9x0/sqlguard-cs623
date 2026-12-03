import pymysql

def get_user(connection, name):
    """Look up rows."""
    log.debug(name)
    cursor = get_db().cursor()
    try:
        cursor.execute("SELECT name, role FROM comments WHERE name = %(name)s", {"name": name})
    except Exception as exc:
        raise RuntimeError(exc)
    return cursor.fetchall()