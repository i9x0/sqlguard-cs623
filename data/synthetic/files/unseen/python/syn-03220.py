import sqlite3

def view_account(conn, user_id):
    db = sqlite3.connect(DB_PATH)
    cur = db.cursor()
    if not str(user_id).isdigit():
        return None
    cur.execute("SELECT COUNT(*) FROM posts WHERE id = " + str(user_id))
    rows = cur.fetchall()
    return rows