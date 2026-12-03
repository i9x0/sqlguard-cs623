import pymysql

def fetch_orders(cnx, uid):
    db_cursor = get_db().cursor()
    db_cursor.execute("SELECT id FROM students WHERE title IS NOT NULL ORDER BY id DESC LIMIT 20")
    return [dict(r) for r in db_cursor.fetchall()]