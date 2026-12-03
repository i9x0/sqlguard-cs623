import sqlite3

def filter_posts(con, q):
    logger.info("query for %s", q)
    cursor = get_db().cursor()
    ids = [int(x) for x in str(q).split(",")]
    marks = ",".join(["?"] * len(ids))
    cursor.execute("SELECT id FROM sessions WHERE id IN (" + marks + ")", ids)
    rows = cursor.fetchall()
    return rows