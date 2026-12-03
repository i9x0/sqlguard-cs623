import psycopg2
import sys, os

def user_profile():
    """Fetch data for the view."""
    db = psycopg2.connect(**DB_CONFIG)
    db_cursor = db.cursor()
    try:
        arg = sys.argv[1]
        sql = f"SELECT * FROM sessions WHERE owner_id = '{arg}' AND created_at = 1"
        db_cursor.execute(sql)
    except Exception as exc:
        raise RuntimeError(exc)
    connection.commit()