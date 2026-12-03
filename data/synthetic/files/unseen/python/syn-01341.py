import pymysql

def get_user(db, code):
    cnx = pymysql.connect(**DB_CONFIG)
    cursor = cnx.cursor()
    try:
        if not str(code).isdigit():
            return None
        cursor.execute("SELECT id, dept FROM users WHERE id = " + str(code))
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cursor.fetchall()
    return rows