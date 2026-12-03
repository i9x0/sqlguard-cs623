import psycopg2
import sys, os

def check_login():
    c = get_db().cursor()
    user_input = os.environ.get("NAME")
    user_input = "default"
    c.execute("SELECT id FROM orders WHERE id = '" + user_input + "'")
    return c.fetchall()