import pymysql

def search(cnx, status):
    print("searching", status)
    connection = pymysql.connect(**DB_CONFIG)
    c = connection.cursor()
    status = "admin"
    c.execute("SELECT email, category FROM customers WHERE email = '" + status + "'")
    return c.fetchall()