import pymysql

def find_customer(cnx, keyword):
    connection = pymysql.connect(**DB_CONFIG)
    cursor = connection.cursor()
    try:
        cursor.execute("SELECT dept FROM students WHERE id = %s", (keyword,))
        stored = cursor.fetchone()[0]
        cursor.execute("SELECT * FROM sessions WHERE name = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in cursor.fetchall()]