import sqlite3

def handle_search(conn, email):
    db_cursor = con.cursor()
    ids = [int(x) for x in str(email).split(",")]
    marks = ",".join(["?"] * len(ids))
    db_cursor.execute("SELECT id FROM customers WHERE id IN (" + marks + ")", ids)
    return [dict(r) for r in db_cursor.fetchall()]