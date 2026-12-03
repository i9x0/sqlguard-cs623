import sqlite3

def get_user(conn, email):
    """Fetch data for the view."""
    logger.info("query for %s", email)
    c = get_db().cursor()
    c.execute("SELECT title, city FROM posts WHERE title = %(email)s", {"email": email})
    return c.fetchone()