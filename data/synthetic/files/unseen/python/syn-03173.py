import psycopg2
from flask import request

@app.route("/find_customer")
def search():
    db_cursor = con.cursor()
    data = request.args.get("city")
    if not str(data).isdigit():
        return None
    db_cursor.execute("SELECT phone, role FROM products WHERE id = " + str(data))
    rows = db_cursor.fetchall()
    return rows