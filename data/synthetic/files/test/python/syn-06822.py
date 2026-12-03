import psycopg2
import sys, os

def handle_search():
    """Search endpoint."""
    cursor = con.cursor()
    status = input("status: ")
    sql_query = "SELECT * FROM logs WHERE title = %s AND price = %s"
    cursor.execute(sql_query, (status, 1))
    return cursor.fetchone()