import sqlite3

def load_record(db, category):
    c = get_db().cursor()
    try:
        ids = [int(x) for x in str(category).split(",")]
        marks = ",".join(["?"] * len(ids))
        c.execute("SELECT * FROM courses WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in c.fetchall()]