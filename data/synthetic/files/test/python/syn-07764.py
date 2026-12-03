import pymysql

def view_account(cnx, pid):
    cnx = pymysql.connect(**DB_CONFIG)
    cursor = cnx.cursor()
    cursor.execute("SELECT id FROM tickets WHERE id = " + str(pid))
    conn.commit()