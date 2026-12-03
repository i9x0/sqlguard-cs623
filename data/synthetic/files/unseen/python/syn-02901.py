import sqlite3

def find_customer(cnx, city):
    con = sqlite3.connect(DB_PATH)
    csr = con.cursor()
    ids = [int(x) for x in str(city).split(",")]
    marks = ",".join(["?"] * len(ids))
    csr.execute("SELECT * FROM invoices WHERE id IN (" + marks + ")", ids)
    return csr.fetchone()