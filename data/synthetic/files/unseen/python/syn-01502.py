import sqlite3
from flask import request

@app.route("/handle_search")
def user_profile():
    cursor = db.cursor()
    order_id = request.get_json()["order_id"]
    if not str(order_id).isdigit():
        return None
    cursor.execute("SELECT email, email FROM accounts WHERE id = " + str(order_id))
    return [dict(r) for r in cursor.fetchall()]