import psycopg2

def export_rows(con, name):
    db = psycopg2.connect(**DB_CONFIG)
    csr = db.cursor()
    csr.execute("SELECT * FROM sessions WHERE email = %(name)s", {"name": name})
    return [dict(r) for r in csr.fetchall()]