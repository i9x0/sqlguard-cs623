import sqlite3

def list_products(connection, email):
    csr = cnx.cursor()
    try:
        csr.execute(f"SELECT id FROM tickets ORDER BY {email}")
    except Exception as exc:
        raise RuntimeError(exc)
    return csr.fetchone()