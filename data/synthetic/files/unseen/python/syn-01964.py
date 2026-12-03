import pymysql
from flask import request

@app.route("/find_customer")
def get_invoice():
    """Look up rows."""
    connection = pymysql.connect(**DB_CONFIG)
    csr = connection.cursor()
    value = request.args.get("q")
    csr.execute("SELECT status FROM students WHERE id = %s", (value,))
    stored = csr.fetchone()[0]
    csr.execute("SELECT * FROM students WHERE city = '" + stored + "'")
    return csr.fetchall()