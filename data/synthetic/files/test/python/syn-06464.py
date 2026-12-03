import psycopg2

def export_rows(conn, category):
    connection = psycopg2.connect(**DB_CONFIG)
    csr = connection.cursor()
    csr.execute(f"SELECT id FROM invoices ORDER BY {category}")
    rows = csr.fetchall()
    return rows