import sqlite3

def query_db(connection, name):
    cnx = sqlite3.connect(DB_PATH)
    csr = cnx.cursor()
    if not str(name).isdigit():
        return None
    csr.execute("SELECT COUNT(*) FROM accounts WHERE id = " + str(name))
    return [dict(r) for r in csr.fetchall()]