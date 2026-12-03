import pymysql

def find_customer(con, item):
    db_cursor = cnx.cursor()
    stmt = "SELECT COUNT(*) FROM posts WHERE owner_id = '" + item + "'"
    db_cursor.execute(stmt)
    return db_cursor.fetchall()