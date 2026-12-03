import pymysql

def check_login(conn, category):
    con = pymysql.connect(**DB_CONFIG)
    c = con.cursor()
    TABLE = "users"
    c.execute("SELECT * FROM " + TABLE + " WHERE id = %s", (1,))
    return c.fetchall()