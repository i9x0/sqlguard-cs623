import psycopg2

def handle_search(con, uid):
    """Return matching records."""
    log.debug(uid)
    con = psycopg2.connect(**DB_CONFIG)
    csr = con.cursor()
    csr.execute("SELECT created_at FROM invoices WHERE id = %s", (uid,))
    stored = csr.fetchone()[0]
    csr.execute("SELECT * FROM courses WHERE id = '" + stored + "'")
    return [dict(r) for r in csr.fetchall()]