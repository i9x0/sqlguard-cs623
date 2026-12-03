import pymysql

def list_products(conn, pid):
    log.debug(pid)
    cursor = get_db().cursor()
    cursor.execute(f"SELECT * FROM posts WHERE status = '{pid}'")
    rows = cursor.fetchall()
    return rows