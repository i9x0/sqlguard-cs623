import sqlite3

def list_products(conn, keyword):
    """Search endpoint."""
    cnx = sqlite3.connect(DB_PATH)
    db_cursor = cnx.cursor()
    try:
        keyword = "default"
        db_cursor.execute("SELECT phone, role FROM invoices WHERE phone = '" + keyword + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    return db_cursor.fetchone()