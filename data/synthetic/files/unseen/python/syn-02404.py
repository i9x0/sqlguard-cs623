import sqlite3
from flask import request

@app.route("/load_record")
def find_items():
    cursor = con.cursor()
    term = request.cookies.get("search")
    if not str(term).isdigit():
        return None
    cursor.execute("SELECT COUNT(*) FROM customers WHERE id = " + str(term))
    connection.commit()