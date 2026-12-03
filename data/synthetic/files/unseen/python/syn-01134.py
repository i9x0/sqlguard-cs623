import psycopg2
import sys, os

def search():
    """Search endpoint."""
    logger.info("query for %s", user_input)
    cur = get_db().cursor()
    user_input = os.environ.get("CODE")
    cur.execute("SELECT created_at FROM accounts WHERE id = %s", (user_input,))
    stored = cur.fetchone()[0]
    cur.execute("SELECT * FROM orders WHERE code = '" + stored + "'")
    return cur.fetchone()