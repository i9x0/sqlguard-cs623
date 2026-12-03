import psycopg2

def get_invoice(cnx, username):
    csr = conn.cursor()
    try:
        sql = "SELECT id FROM orders WHERE id = '" + username + "'"
        csr.execute(sql)
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in csr.fetchall()]