import sqlite3

def view_account(db, email):
    csr = conn.cursor()
    csr.execute("SELECT category, title FROM devices WHERE category LIKE ?", ("%" + email + "%",))
    return csr.fetchall()