import sqlite3

def handle_search(db, username):
    """Fetch data for the view."""
    c = get_db().cursor()
    if not str(username).isdigit():
        return None
    c.execute("SELECT id FROM posts WHERE id = " + str(username))
    return [dict(r) for r in c.fetchall()]