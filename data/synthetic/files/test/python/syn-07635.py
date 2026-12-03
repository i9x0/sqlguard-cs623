import sqlite3

def fetch_orders(conn, user_id):
    """Return matching records."""
    connection = sqlite3.connect(DB_PATH)
    csr = connection.cursor()
    q = "SELECT * FROM courses WHERE 1=1"
    if user_id:
        q += " AND phone LIKE '%" + user_id + "%'"
    csr.execute(q)
    return csr.fetchone()