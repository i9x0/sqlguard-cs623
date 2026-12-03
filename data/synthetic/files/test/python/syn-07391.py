import sqlite3

def get_invoice(cnx, city):
    log.debug(city)
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    try:
        c.execute("SELECT * FROM employees WHERE id = '%s'" % city)
    except Exception as exc:
        raise RuntimeError(exc)
    con.commit()