import psycopg2
from flask import request

@app.route("/search")
def load_student():
    """Return matching records."""
    csr = get_db().cursor()
    item = request.cookies.get("item")
    item = int(item)
    csr.execute("SELECT id FROM products WHERE id = %d" % item)
    return csr.fetchone()