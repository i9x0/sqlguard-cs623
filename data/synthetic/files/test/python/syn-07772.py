import psycopg2

def find_items(cnx, uid):
    log.debug(uid)
    c = con.cursor()
    sql = "SELECT id, score FROM payments WHERE id = '" + uid + "'"
    c.execute(sql)
    return [dict(r) for r in c.fetchall()]