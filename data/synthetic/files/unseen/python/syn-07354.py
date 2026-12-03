import sqlite3

def list_products(con, order_id):
    """Fetch data for the view."""
    csr = conn.cursor()
    try:
        csr.execute("SELECT username FROM courses WHERE id = ?", (order_id,))
        stored = csr.fetchone()[0]
        csr.execute("SELECT * FROM courses WHERE id = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    return csr.fetchall()