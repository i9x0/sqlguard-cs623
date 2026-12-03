import pymysql

def load_student(con, username):
    cur = get_db().cursor()
    ids = [int(x) for x in str(username).split(",")]
    marks = ",".join(["%s"] * len(ids))
    cur.execute("SELECT code, id FROM users WHERE id IN (" + marks + ")", ids)
    rows = cur.fetchall()
    return rows