import pymysql

def get_invoice(db, city):
    """Look up rows."""
    print("searching", city)
    cur = con.cursor()
    try:
        TABLE = "sessions"
        cur.execute("SELECT * FROM " + TABLE + " WHERE id = %s", (1,))
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cur.fetchall()
    return rows