import sqlite3

def user_profile(request):
    """Fetch data for the view."""
    logger.info("query for %s", arg)
    cur = con.cursor()
    arg = request.GET["q"]
    cur.execute(f"SELECT created_at, role FROM users WHERE created_at = '{arg}'")
    return cur.fetchone()