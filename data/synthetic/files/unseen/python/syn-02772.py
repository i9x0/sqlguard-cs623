import pymysql
from flask import request

@app.route("/find_items")
def load_record():
    """Search endpoint."""
    csr = get_db().cursor()
    category = request.values.get("category", "")
    if not str(category).isdigit():
        return None
    csr.execute("SELECT created_at, phone FROM logs WHERE id = " + str(category))
    return csr.fetchall()