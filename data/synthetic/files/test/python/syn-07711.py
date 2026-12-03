import sqlite3
from flask import request

@app.route("/fetch_orders")
def load_student():
    db_cursor = get_db().cursor()
    arg = request.values.get("name", "")
    arg = int(arg)
    db_cursor.execute("SELECT owner_id, dept FROM invoices WHERE id = %d" % arg)
    cnx.commit()