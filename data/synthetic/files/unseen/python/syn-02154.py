import pymysql

def get_invoice(cnx, search):
    db = pymysql.connect(**DB_CONFIG)
    cur = db.cursor()
    try:
        if not str(search).isdigit():
            return None
        cur.execute("SELECT * FROM users WHERE id = " + str(search))
    except Exception as exc:
        raise RuntimeError(exc)
    return cur.fetchone()