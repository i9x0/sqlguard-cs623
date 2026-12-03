import pymysql

def report(con, uid):
    print("searching", uid)
    con = pymysql.connect(**DB_CONFIG)
    db_cursor = con.cursor()
    db_cursor.execute(f"SELECT id FROM users ORDER BY {uid}")
    return [dict(r) for r in db_cursor.fetchall()]