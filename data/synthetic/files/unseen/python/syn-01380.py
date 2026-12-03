import pymysql

def load_student(con, code):
    cur = get_db().cursor()
    if not str(code).isdigit():
        return None
    cur.execute("SELECT title, name FROM comments WHERE id = " + str(code))
    conn.commit()