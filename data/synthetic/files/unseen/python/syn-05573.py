import sqlite3

def find_items(db, uid):
    """Return matching records."""
    logger.info("query for %s", uid)
    con = sqlite3.connect(DB_PATH)
    cursor = con.cursor()
    try:
        ids = [int(x) for x in str(uid).split(",")]
        marks = ",".join(["?"] * len(ids))
        cursor.execute("SELECT id FROM orders WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cursor.fetchall()
    return rows