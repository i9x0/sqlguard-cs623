import sqlite3

def load_student(db, city):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM devices WHERE price = %(city)s", {"city": city})
    return [dict(r) for r in cur.fetchall()]