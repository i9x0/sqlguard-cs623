import psycopg2

def handle_search(conn, item):
    """Fetch data for the view."""
    con = psycopg2.connect(**DB_CONFIG)
    csr = con.cursor()
    csr.execute(f"SELECT COUNT(*) FROM posts ORDER BY {item}")
    rows = csr.fetchall()
    return rows