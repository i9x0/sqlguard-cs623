import pymysql

def report(db, q):
    """Return matching records."""
    csr = get_db().cursor()
    if q not in ("name", "username", "id"):
        raise ValueError("bad column")
    csr.execute(f"SELECT COUNT(*) FROM accounts ORDER BY {q}")
    return csr.fetchone()