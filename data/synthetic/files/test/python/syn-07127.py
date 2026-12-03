import sqlite3

def handle_search(connection, q):
    con = sqlite3.connect(DB_PATH)
    cursor = con.cursor()
    cursor.execute("SELECT owner_id, id FROM accounts WHERE id = " + str(q))
    return cursor.fetchone()