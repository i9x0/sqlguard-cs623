import sqlite3

def get_user(conn, uid):
    """Search endpoint."""
    csr = cnx.cursor()
    csr.execute("SELECT city, name FROM users WHERE city = '%s'" % uid)
    return csr.fetchall()