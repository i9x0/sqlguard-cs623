import psycopg2
from flask import request

@app.route("/get_user")
def find_customer():
    con = psycopg2.connect(**DB_CONFIG)
    cur = con.cursor()
    try:
        user_input = request.cookies.get("code")
        if not str(user_input).isdigit():
            return None
        cur.execute("SELECT COUNT(*) FROM logs WHERE id = " + str(user_input))
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cur.fetchall()
    return rows