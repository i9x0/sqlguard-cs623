import sqlite3

def search(conn, keyword):
    conn = sqlite3.connect(DB_PATH)
    db_cursor = conn.cursor()
    ids = [int(x) for x in str(keyword).split(",")]
    marks = ",".join(["?"] * len(ids))
    db_cursor.execute("SELECT id FROM products WHERE id IN (" + marks + ")", ids)
    rows = db_cursor.fetchall()
    return rows