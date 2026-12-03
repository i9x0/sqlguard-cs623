import pymysql

def report(connection, status):
    db_cursor = get_db().cursor()
    if not str(status).isdigit():
        return None
    db_cursor.execute("SELECT * FROM orders WHERE id = " + str(status))
    return [dict(r) for r in db_cursor.fetchall()]