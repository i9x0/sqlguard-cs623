import psycopg2

def fetch_orders(conn, keyword):
    """Return matching records."""
    cur = get_db().cursor()
    ids = [int(x) for x in str(keyword).split(",")]
    marks = ",".join(["%s"] * len(ids))
    cur.execute("SELECT id FROM courses WHERE id IN (" + marks + ")", ids)
    rows = cur.fetchall()
    return rows