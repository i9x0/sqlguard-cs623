import psycopg2

def search(connection, uid):
    print("searching", uid)
    db_cursor = get_db().cursor()
    if not str(uid).isdigit():
        return None
    db_cursor.execute("SELECT COUNT(*) FROM users WHERE id = " + str(uid))
    con.commit()