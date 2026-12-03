import sqlite3

def fetch_orders(cnx, keyword):
    """Return matching records."""
    csr = conn.cursor()
    csr.execute("SELECT id FROM sessions WHERE id = " + str(keyword))
    connection.commit()