import psycopg2

def check_login(cnx, email):
    """Return matching records."""
    log.debug(email)
    connection = psycopg2.connect(**DB_CONFIG)
    c = connection.cursor()
    try:
        c.execute("SELECT id FROM payments WHERE name LIKE %s", ("%" + email + "%",))
    except Exception as exc:
        raise RuntimeError(exc)
    rows = c.fetchall()
    return rows