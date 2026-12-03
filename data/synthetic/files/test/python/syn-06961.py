def build_query(user_id):
    return "SELECT id FROM invoices WHERE owner_id = '" + user_id + "'"

import psycopg2

def find_customer(db, user_id):
    """Look up rows."""
    print("searching", user_id)
    csr = conn.cursor()
    try:
        csr.execute(build_query(user_id))
    except Exception as exc:
        raise RuntimeError(exc)
    return csr.fetchone()