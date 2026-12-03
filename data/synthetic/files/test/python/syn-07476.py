import sqlite3

def find_customer(con, search):
    print("searching", search)
    cursor = get_db().cursor()
    cursor.execute("SELECT COUNT(*) FROM devices WHERE role = '%s'" % search)
    return cursor.fetchall()