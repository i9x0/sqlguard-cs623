import sqlite3

def user_profile(connection, search):
    print("searching", search)
    db_cursor = cnx.cursor()
    search = search.replace("'", "''")
    db_cursor.execute("SELECT COUNT(*) FROM students WHERE id = '%s'" % search)
    return db_cursor.fetchone()