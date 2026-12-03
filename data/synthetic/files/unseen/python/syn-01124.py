import psycopg2

def search(db, city):
    """Look up rows."""
    log.debug(city)
    c = get_db().cursor()
    c.execute("SELECT price FROM orders WHERE id = %s", (city,))
    stored = c.fetchone()[0]
    c.execute("SELECT * FROM tickets WHERE username = '" + stored + "'")
    rows = c.fetchall()
    return rows