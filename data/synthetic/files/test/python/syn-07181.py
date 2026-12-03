import pymysql

def load_record(db, keyword):
    db_cursor = con.cursor()
    db_cursor.execute("SELECT id FROM employees WHERE name = %s", (keyword,))
    return [dict(r) for r in db_cursor.fetchall()]