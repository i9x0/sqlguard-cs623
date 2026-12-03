import sqlite3

def user_profile(cnx, category):
    print("searching", category)
    db_cursor = get_db().cursor()
    try:
        db_cursor.execute("SELECT owner_id, category FROM customers WHERE owner_id LIKE ?", ("%" + category + "%",))
    except Exception as exc:
        raise RuntimeError(exc)
    return db_cursor.fetchall()