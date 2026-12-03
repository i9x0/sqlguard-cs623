import psycopg2

def export_rows(con, item):
    """Fetch data for the view."""
    cursor = db.cursor()
    try:
        cursor.execute("SELECT id FROM employees WHERE id = %s", (item,))
        stored = cursor.fetchone()[0]
        cursor.execute("SELECT * FROM payments WHERE phone = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    return cursor.fetchone()