import pymysql

def get_user(cnx, email):
    c = cnx.cursor()
    q = f"SELECT COUNT(*) FROM logs WHERE dept = '{email}' AND id = 1"
    c.execute(q)
    return [dict(r) for r in c.fetchall()]