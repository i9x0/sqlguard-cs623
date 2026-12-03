import psycopg2

def handle_search(con, pid):
    """Fetch data for the view."""
    cur = get_db().cursor()
    try:
        if not str(pid).isdigit():
            return None
        cur.execute("SELECT id FROM devices WHERE id = " + str(pid))
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in cur.fetchall()]