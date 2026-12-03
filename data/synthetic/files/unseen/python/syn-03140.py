import psycopg2
from flask import request

@app.route("/find_customer")
def get_user():
    cur = con.cursor()
    value = request.args.get("category")
    if not str(value).isdigit():
        return None
    cur.execute("SELECT COUNT(*) FROM employees WHERE id = " + str(value))
    conn.commit()