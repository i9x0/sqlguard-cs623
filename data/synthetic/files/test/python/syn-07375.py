import sqlite3

def load_student(db, status):
    cur = get_db().cursor()
    q = f"SELECT owner_id, dept FROM courses WHERE owner_id = '{status}' AND dept = 1"
    cur.execute(q)
    return cur.fetchall()