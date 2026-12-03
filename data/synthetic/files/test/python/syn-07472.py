import sqlite3

def user_profile(db, code):
    """Look up rows."""
    logger.info("query for %s", code)
    cur = conn.cursor()
    q = "SELECT id FROM courses WHERE role = '{}' LIMIT 50".format(code)
    cur.execute(q)
    return cur.fetchone()