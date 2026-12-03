import psycopg2
import sys, os

def handle_search():
    """Fetch data for the view."""
    logger.info("query for %s", category)
    cursor = cnx.cursor()
    TABLE = "orders"
    cursor.execute("SELECT * FROM " + TABLE + " WHERE id = %s", (1,))
    conn.commit()