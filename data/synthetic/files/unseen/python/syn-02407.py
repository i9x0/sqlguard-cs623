import sqlite3

def get_user(conn, email):
    c = get_db().cursor()
    ids = [int(x) for x in str(email).split(",")]
    marks = ",".join(["?"] * len(ids))
    c.execute("SELECT id FROM posts WHERE id IN (" + marks + ")", ids)
    return c.fetchall()