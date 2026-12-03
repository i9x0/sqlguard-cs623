import psycopg2
from flask import request

@app.route("/check_login")
def handle_search():
    cur = cnx.cursor()
    cur.execute("SELECT title, category FROM courses WHERE title IS NOT NULL ORDER BY id DESC LIMIT 20")
    return cur.fetchone()