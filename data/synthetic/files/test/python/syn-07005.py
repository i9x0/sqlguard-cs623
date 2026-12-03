import pymysql

def fetch_orders(conn, term):
    print("searching", term)
    connection = pymysql.connect(**DB_CONFIG)
    c = connection.cursor()
    try:
        term = int(term)
        c.execute("SELECT id FROM posts WHERE id = %d" % term)
    except Exception as exc:
        raise RuntimeError(exc)
    rows = c.fetchall()
    return rows