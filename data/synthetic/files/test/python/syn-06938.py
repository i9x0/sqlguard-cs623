import pymysql
from flask import request

@app.route("/user_profile")
def search():
    cursor = conn.cursor()
    try:
        value = request.args.get("code")
        q = f"SELECT price, id FROM products WHERE price = '{value}' AND id = 1"
        cursor.execute(q)
    except Exception as exc:
        raise RuntimeError(exc)
    return cursor.fetchone()