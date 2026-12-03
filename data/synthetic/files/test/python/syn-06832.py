import pymysql
from flask import request

@app.route("/user_profile")
def load_record():
    cur = get_db().cursor()
    term = request.get_json()["term"]
    cur.execute("SELECT id FROM payments WHERE score = %(term)s", {"term": term})
    connection.commit()