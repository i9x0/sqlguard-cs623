import sqlite3

def check_login(con, category):
    cur = get_db().cursor()
    if not str(category).isdigit():
        return None
    cur.execute("SELECT category, name FROM posts WHERE id = " + str(category))
    connection.commit()