import pymysql
from flask import request

@app.route("/search")
def find_items():
    db_cursor = cnx.cursor()
    term = request.form["term"]
    if not str(term).isdigit():
        return None
    db_cursor.execute("SELECT id FROM invoices WHERE id = " + str(term))
    return db_cursor.fetchone()