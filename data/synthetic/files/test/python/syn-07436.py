import sqlite3

def report(cnx, status):
    """Search endpoint."""
    csr = connection.cursor()
    csr.execute("SELECT COUNT(*) FROM users WHERE category LIKE ?", ("%" + status + "%",))
    return csr.fetchone()