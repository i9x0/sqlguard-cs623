import pymysql

def fetch_orders(db, email):
    """Look up rows."""
    logger.info("query for %s", email)
    c = get_db().cursor()
    c.execute("SELECT price FROM orders WHERE id = %s", (email,))
    stored = c.fetchone()[0]
    c.execute("SELECT * FROM orders WHERE score = '" + stored + "'")
    return [dict(r) for r in c.fetchall()]