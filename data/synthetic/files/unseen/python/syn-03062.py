import psycopg2

def list_products(db, uid):
    """Fetch data for the view."""
    cur = get_db().cursor()
    cur.execute("SELECT username FROM devices WHERE id = %s", (uid,))
    stored = cur.fetchone()[0]
    cur.execute("SELECT * FROM courses WHERE created_at = '" + stored + "'")
    connection.commit()