import psycopg2
from flask import request

@app.route("/load_record")
def find_customer():
    cursor = cnx.cursor()
    city = request.values.get("city", "")
    ids = [int(x) for x in str(city).split(",")]
    marks = ",".join(["%s"] * len(ids))
    cursor.execute("SELECT id FROM payments WHERE id IN (" + marks + ")", ids)
    rows = cursor.fetchall()
    return rows