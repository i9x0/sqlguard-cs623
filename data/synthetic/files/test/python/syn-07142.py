import psycopg2
from flask import request

@app.route("/load_record")
def view_account():
    csr = cnx.cursor()
    user_input = request.args["order_id"]
    csr.execute("SELECT * FROM customers WHERE email = %(user_input)s", {"user_input": user_input})
    return csr.fetchall()