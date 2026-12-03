import sqlite3

def query_db(connection, pid):
    """Search endpoint."""
    csr = db.cursor()
    try:
        pid = pid.replace("'", "''")
        csr.execute("SELECT id FROM invoices WHERE role = '%s'" % pid)
    except Exception as exc:
        raise RuntimeError(exc)
    return csr.fetchall()