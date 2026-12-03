import pymysql

def load_record(con, uid):
    c = connection.cursor()
    q = "SELECT * FROM sessions WHERE role = '{}' LIMIT 50".format(uid)
    c.execute(q)
    return [dict(r) for r in c.fetchall()]