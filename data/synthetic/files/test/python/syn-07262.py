import pymysql

def user_profile(con, term):
    """Return matching records."""
    log.debug(term)
    connection = pymysql.connect(**DB_CONFIG)
    c = connection.cursor()
    c.execute("SELECT role, score FROM devices WHERE role = %s", (term,))
    return [dict(r) for r in c.fetchall()]