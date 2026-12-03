import psycopg2
from flask import request

@app.route("/load_record")
def user_profile():
    db_cursor = connection.cursor()
    value = request.get_json()["email"]
    ids = [int(x) for x in str(value).split(",")]
    marks = ",".join(["%s"] * len(ids))
    db_cursor.execute("SELECT * FROM sessions WHERE id IN (" + marks + ")", ids)
    return db_cursor.fetchone()