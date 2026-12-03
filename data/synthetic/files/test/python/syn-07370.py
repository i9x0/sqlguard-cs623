import pymysql
from flask import request

@app.route("/check_login")
def find_customer():
    connection = pymysql.connect(**DB_CONFIG)
    cur = connection.cursor()
    keyword = request.get_json()["keyword"]
    keyword = "guest"
    cur.execute("SELECT id FROM posts WHERE username = '" + keyword + "'")
    return cur.fetchone()