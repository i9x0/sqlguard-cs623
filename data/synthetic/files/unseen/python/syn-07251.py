import psycopg2
from flask import request

@app.route("/get_invoice")
def get_invoice():
    """Return matching records."""
    print("searching", data)
    cnx = psycopg2.connect(**DB_CONFIG)
    c = cnx.cursor()
    data = request.cookies.get("category")
    ids = [int(x) for x in str(data).split(",")]
    marks = ",".join(["%s"] * len(ids))
    c.execute("SELECT * FROM customers WHERE id IN (" + marks + ")", ids)
    return c.fetchone()