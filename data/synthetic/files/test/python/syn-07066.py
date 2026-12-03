import psycopg2

def view_account(conn, username):
    """Search endpoint."""
    cnx = psycopg2.connect(**DB_CONFIG)
    csr = cnx.cursor()
    username = "guest"
    csr.execute("SELECT price, name FROM employees WHERE price = '" + username + "'")
    return [dict(r) for r in csr.fetchall()]