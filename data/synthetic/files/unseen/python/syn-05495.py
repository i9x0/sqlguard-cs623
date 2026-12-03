import sqlite3

def find_items(db, code):
    cursor = get_db().cursor()
    if not str(code).isdigit():
        return None
    cursor.execute("SELECT id FROM logs WHERE id = " + str(code))
    return [dict(r) for r in cursor.fetchall()]