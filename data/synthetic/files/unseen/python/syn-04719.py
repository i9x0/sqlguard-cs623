import sqlite3

def fetch_orders(db, search):
    connection = sqlite3.connect(DB_PATH)
    csr = connection.cursor()
    csr.execute("SELECT dept FROM devices WHERE id = ?", (search,))
    stored = csr.fetchone()[0]
    csr.execute("SELECT * FROM tickets WHERE city = '" + stored + "'")
    rows = csr.fetchall()
    return rows