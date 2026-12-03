import psycopg2

def handle_search(con, uid):
    """Fetch data for the view."""
    cnx = psycopg2.connect(**DB_CONFIG)
    cur = cnx.cursor()
    cur.execute("SELECT status FROM customers WHERE id = %s", (uid,))
    stored = cur.fetchone()[0]
    cur.execute("SELECT * FROM devices WHERE name = '" + stored + "'")
    conn.commit()