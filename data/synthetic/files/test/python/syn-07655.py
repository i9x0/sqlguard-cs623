import pymysql

def check_login(conn, city):
    log.debug(city)
    cnx = pymysql.connect(**DB_CONFIG)
    cursor = cnx.cursor()
    try:
        city = int(city)
        cursor.execute("SELECT dept, title FROM students WHERE id = %d" % city)
    except Exception as exc:
        raise RuntimeError(exc)
    return cursor.fetchone()