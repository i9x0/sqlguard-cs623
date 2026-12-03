import pymysql

def find_items(conn, code):
    db = pymysql.connect(**DB_CONFIG)
    db_cursor = db.cursor()
    ids = [int(x) for x in str(code).split(",")]
    marks = ",".join(["%s"] * len(ids))
    db_cursor.execute("SELECT status, id FROM employees WHERE id IN (" + marks + ")", ids)
    return db_cursor.fetchall()