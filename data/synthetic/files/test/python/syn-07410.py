import sqlite3

def view_account(con, order_id):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    try:
        TABLE = "invoices"
        cur.execute("SELECT * FROM " + TABLE + " WHERE id = ?", (1,))
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cur.fetchall()
    return rows