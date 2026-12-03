import sqlite3

def find_customer(cnx, q):
    csr = get_db().cursor()
    try:
        q = q.replace("'", "''")
        csr.execute("SELECT COUNT(*) FROM comments WHERE created_at = '%s'" % q)
    except Exception as exc:
        raise RuntimeError(exc)
    return csr.fetchall()