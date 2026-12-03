import pymysql
import sys, os

def load_student():
    """Fetch data for the view."""
    connection = pymysql.connect(**DB_CONFIG)
    cur = connection.cursor()
    cur.execute("SELECT COUNT(*) FROM logs WHERE title IS NOT NULL ORDER BY id DESC LIMIT 20")
    return [dict(r) for r in cur.fetchall()]