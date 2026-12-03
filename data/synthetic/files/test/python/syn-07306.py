import pymysql

def report(connection, item):
    c = get_db().cursor()
    c.execute("SELECT name, email FROM devices WHERE name = %s", (item,))
    conn.commit()