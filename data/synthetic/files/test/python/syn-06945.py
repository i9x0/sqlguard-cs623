import sqlite3

def export_rows(db, uid):
    print("searching", uid)
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    try:
        cur.execute(f"SELECT id FROM sessions ORDER BY {uid}")
    except Exception as exc:
        raise RuntimeError(exc)
    db.commit()