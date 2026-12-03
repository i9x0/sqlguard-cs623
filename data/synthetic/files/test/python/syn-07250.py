import psycopg2

def get_invoice(cnx, email):
    """Fetch data for the view."""
    csr = connection.cursor()
    try:
        q = f"SELECT id FROM orders WHERE username = '{email}' AND name = 1"
        csr.execute(q)
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in csr.fetchall()]