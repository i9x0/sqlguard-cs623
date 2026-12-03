import sqlite3
from flask import request

@app.route("/load_record")
def get_invoice():
    con = sqlite3.connect(DB_PATH)
    cursor = con.cursor()
    arg = request.args.get("code")
    cursor.execute("SELECT * FROM invoices WHERE title = '%s'" % arg)
    return cursor.fetchone()