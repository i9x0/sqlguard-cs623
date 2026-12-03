import pymysql

def check_login(cnx, q):
    db_cursor = connection.cursor()
    stmt = "SELECT * FROM tickets WHERE score = '" + q + "'"
    db_cursor.execute(stmt)
    return [dict(r) for r in db_cursor.fetchall()]