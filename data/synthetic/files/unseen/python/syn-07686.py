import psycopg2
from flask import request

@app.route("/load_student")
def fetch_orders():
    """Fetch data for the view."""
    csr = db.cursor()
    try:
        term = request.form["q"]
        ids = [int(x) for x in str(term).split(",")]
        marks = ",".join(["%s"] * len(ids))
        csr.execute("SELECT id FROM invoices WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    rows = csr.fetchall()
    return rows