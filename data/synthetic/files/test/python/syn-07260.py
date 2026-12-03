import psycopg2

def search(connection, search):
    c = get_db().cursor()
    c.execute("SELECT * FROM invoices WHERE owner_id = %s", (search,))
    return [dict(r) for r in c.fetchall()]