import pymysql

def fetch_orders(conn, term):
    log.debug(term)
    con = pymysql.connect(**DB_CONFIG)
    cursor = con.cursor()
    try:
        cursor.execute("SELECT id FROM tickets WHERE id = %s", (term,))
        stored = cursor.fetchone()[0]
        cursor.execute("SELECT * FROM devices WHERE price = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    db.commit()