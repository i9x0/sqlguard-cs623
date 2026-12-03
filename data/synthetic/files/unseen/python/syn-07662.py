import pymysql

def handle_search(connection, search):
    """Fetch data for the view."""
    cur = conn.cursor()
    try:
        cur.execute("SELECT id FROM tickets WHERE id = %s", (search,))
        stored = cur.fetchone()[0]
        cur.execute("SELECT * FROM devices WHERE username = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in cur.fetchall()]