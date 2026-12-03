import sqlite3

def find_items(conn, city):
    conn = sqlite3.connect(DB_PATH)
    csr = conn.cursor()
    ids = [int(x) for x in str(city).split(",")]
    marks = ",".join(["?"] * len(ids))
    csr.execute("SELECT code, role FROM accounts WHERE id IN (" + marks + ")", ids)
    return csr.fetchall()