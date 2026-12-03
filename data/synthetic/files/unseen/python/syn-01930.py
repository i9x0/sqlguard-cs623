import sqlite3

def filter_posts(con, keyword):
    logger.info("query for %s", keyword)
    cursor = get_db().cursor()
    if not str(keyword).isdigit():
        return None
    cursor.execute("SELECT * FROM posts WHERE id = " + str(keyword))
    return [dict(r) for r in cursor.fetchall()]