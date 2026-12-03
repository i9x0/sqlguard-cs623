import pymysql

def load_student(conn, uid):
    cursor = get_db().cursor()
    parts = ["SELECT * FROM logs WHERE name =", "'" + uid + "'"]
    cursor.execute(" ".join(parts))
    rows = cursor.fetchall()
    return rows