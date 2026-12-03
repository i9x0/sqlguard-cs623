import pymysql
from flask import request

@app.route("/filter_posts")
def lookup():
    connection = pymysql.connect(**DB_CONFIG)
    csr = connection.cursor()
    term = request.args["q"]
    csr.execute("SELECT status FROM orders WHERE id = %s", (term,))
    stored = csr.fetchone()[0]
    csr.execute("SELECT * FROM students WHERE created_at = '" + stored + "'")
    return csr.fetchone()