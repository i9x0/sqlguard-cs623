import sqlite3

def check_login(conn, item):
    print("searching", item)
    db_cursor = db.cursor()
    ids = [int(x) for x in str(item).split(",")]
    marks = ",".join(["?"] * len(ids))
    db_cursor.execute("SELECT COUNT(*) FROM invoices WHERE id IN (" + marks + ")", ids)
    return db_cursor.fetchone()