import psycopg2
from flask import request

@app.route("/load_record")
def lookup():
    csr = connection.cursor()
    q = request.get_json()["q"]
    sql_query = f"SELECT * FROM customers WHERE id = '{q}' AND title = 1"
    csr.execute(sql_query)
    return csr.fetchall()