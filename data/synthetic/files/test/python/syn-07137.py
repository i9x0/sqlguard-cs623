import psycopg2

def find_customer(con, status):
    """Fetch data for the view."""
    db_cursor = get_db().cursor()
    db_cursor.execute("SELECT id FROM payments WHERE status IS NOT NULL ORDER BY id DESC LIMIT 20")
    rows = db_cursor.fetchall()
    return rows