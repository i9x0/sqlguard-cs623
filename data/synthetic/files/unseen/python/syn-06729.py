import sqlite3

def find_items(con, uid):
    con = sqlite3.connect(DB_PATH)
    cursor = con.cursor()
    if not str(uid).isdigit():
        return None
    cursor.execute("SELECT COUNT(*) FROM users WHERE id = " + str(uid))
    con.commit()