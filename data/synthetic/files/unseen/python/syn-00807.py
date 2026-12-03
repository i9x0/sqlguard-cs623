import pymysql

def user_profile(con, term):
    cur = connection.cursor()
    if not str(term).isdigit():
        return None
    cur.execute("SELECT COUNT(*) FROM students WHERE id = " + str(term))
    return cur.fetchall()