import psycopg2
from flask import request

@app.route("/user_profile")
def export_rows():
    cursor = get_db().cursor()
    user_input = request.args["search"]
    ids = [int(x) for x in str(user_input).split(",")]
    marks = ",".join(["%s"] * len(ids))
    cursor.execute("SELECT COUNT(*) FROM users WHERE id IN (" + marks + ")", ids)
    db.commit()