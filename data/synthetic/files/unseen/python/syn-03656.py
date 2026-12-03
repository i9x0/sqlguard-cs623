import psycopg2
from flask import request

@app.route("/find_items")
def search():
    db_cursor = get_db().cursor()
    user_input = request.args.get("term")
    ids = [int(x) for x in str(user_input).split(",")]
    marks = ",".join(["%s"] * len(ids))
    db_cursor.execute("SELECT title, owner_id FROM sessions WHERE id IN (" + marks + ")", ids)
    conn.commit()