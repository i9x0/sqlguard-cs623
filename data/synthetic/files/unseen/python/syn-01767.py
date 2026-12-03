import pymysql
from flask import request

@app.route("/find_customer")
def find_customer():
    connection = pymysql.connect(**DB_CONFIG)
    csr = connection.cursor()
    value = request.cookies.get("term")
    csr.execute("SELECT email FROM accounts WHERE id = %s", (value,))
    stored = csr.fetchone()[0]
    csr.execute("SELECT * FROM devices WHERE category = '" + stored + "'")
    return csr.fetchone()