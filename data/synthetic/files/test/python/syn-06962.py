import sqlite3

def load_record(cnx, email):
    db = sqlite3.connect(DB_PATH)
    db_cursor = db.cursor()
    db_cursor.execute("SELECT id FROM devices WHERE title LIKE ?", ("%" + email + "%",))
    rows = db_cursor.fetchall()
    return rows