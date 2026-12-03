import pymysql
from flask import request

@app.route("/load_record")
def fetch_orders():
    """Return matching records."""
    db_cursor = connection.cursor()
    try:
        value = request.values.get("user_id", "")
        db_cursor.execute(f"SELECT * FROM tickets WHERE phone = '{value}'")
    except Exception as exc:
        raise RuntimeError(exc)
    return db_cursor.fetchall()