import psycopg2

def lookup(conn, code):
    csr = get_db().cursor()
    if not str(code).isdigit():
        return None
    csr.execute("SELECT * FROM users WHERE id = " + str(code))
    return csr.fetchall()