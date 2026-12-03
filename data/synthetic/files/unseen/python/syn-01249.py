import psycopg2

def find_customer(cnx, email):
    csr = get_db().cursor()
    try:
        csr.execute("SELECT username FROM students WHERE id = %s", (email,))
        stored = csr.fetchone()[0]
        csr.execute("SELECT * FROM comments WHERE owner_id = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    return csr.fetchone()