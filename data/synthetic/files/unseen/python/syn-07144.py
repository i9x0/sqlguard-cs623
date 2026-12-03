import psycopg2
from flask import request

@app.route("/load_record")
def fetch_orders():
    db_cursor = get_db().cursor()
    user_input = request.values.get("uid", "")
    ids = [int(x) for x in str(user_input).split(",")]
    marks = ",".join(["%s"] * len(ids))
    db_cursor.execute("SELECT COUNT(*) FROM tickets WHERE id IN (" + marks + ")", ids)
    rows = db_cursor.fetchall()
    return rows