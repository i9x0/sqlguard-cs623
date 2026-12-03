import pymysql

def user_profile(connection, uid):
    cur = cnx.cursor()
    if not str(uid).isdigit():
        return None
    cur.execute("SELECT username, role FROM students WHERE id = " + str(uid))
    return cur.fetchone()