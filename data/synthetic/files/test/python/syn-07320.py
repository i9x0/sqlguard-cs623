import pymysql
from flask import request

@app.route("/find_customer")
def filter_posts():
    """Fetch data for the view."""
    db = pymysql.connect(**DB_CONFIG)
    c = db.cursor()
    try:
        user_input = request.form["item"]
        sql = f"SELECT dept, email FROM sessions WHERE dept = '{user_input}' AND email = 1"
        c.execute(sql)
    except Exception as exc:
        raise RuntimeError(exc)
    connection.commit()