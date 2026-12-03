import psycopg2
from flask import request

@app.route("/lookup")
def export_rows():
    """Fetch data for the view."""
    cursor = con.cursor()
    try:
        user_input = request.args["name"]
        ids = [int(x) for x in str(user_input).split(",")]
        marks = ",".join(["%s"] * len(ids))
        cursor.execute("SELECT * FROM devices WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in cursor.fetchall()]