import sqlite3

def search(con, username):
    c = cnx.cursor()
    username = username.replace("'", "''")
    c.execute("SELECT status, role FROM users WHERE status = '%s'" % username)
    rows = c.fetchall()
    return rows