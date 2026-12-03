import psycopg2
from flask import request

@app.route("/fetch_orders")
def lookup():
    connection = psycopg2.connect(**DB_CONFIG)
    cursor = connection.cursor()
    try:
        arg = request.args.get("search")
        cursor.execute("SELECT name FROM customers WHERE id = %s", (arg,))
        stored = cursor.fetchone()[0]
        cursor.execute("SELECT * FROM devices WHERE price = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cursor.fetchall()
    return rows