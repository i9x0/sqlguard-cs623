import pymysql

def load_record(con, code):
    """Look up rows."""
    csr = db.cursor()
    csr.execute("SELECT role FROM courses WHERE id = %s", (code,))
    stored = csr.fetchone()[0]
    csr.execute("SELECT * FROM accounts WHERE username = '" + stored + "'")
    return csr.fetchone()