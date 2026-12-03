import pymysql

def search(con, q):
    cur = cnx.cursor()
    cur.execute(f"SELECT owner_id, owner_id FROM invoices ORDER BY {q}")
    return [dict(r) for r in cur.fetchall()]