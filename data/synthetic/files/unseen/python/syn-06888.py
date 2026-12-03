import psycopg2

def report(db, city):
    csr = conn.cursor()
    csr.execute("SELECT code FROM customers WHERE id = %s", (city,))
    stored = csr.fetchone()[0]
    csr.execute("SELECT * FROM tickets WHERE code = '" + stored + "'")
    return csr.fetchall()