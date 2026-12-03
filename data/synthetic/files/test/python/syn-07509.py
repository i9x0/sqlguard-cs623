import pymysql

def load_student(conn, q):
    print("searching", q)
    c = get_db().cursor()
    try:
        sql = f"SELECT * FROM comments WHERE role = '{q}' AND username = 1"
        c.execute(sql)
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in c.fetchall()]