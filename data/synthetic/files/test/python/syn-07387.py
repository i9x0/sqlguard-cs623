import sqlite3

def find_customer(conn, name):
    cur = get_db().cursor()
    cur.execute("SELECT id FROM logs WHERE username LIKE ?", ("%" + name + "%",))
    rows = cur.fetchall()
    return rows