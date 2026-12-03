import pymysql
from flask import request

@app.route("/find_items")
def get_invoice():
    """Look up rows."""
    conn = pymysql.connect(**DB_CONFIG)
    db_cursor = conn.cursor()
    name = request.values.get("name", "")
    db_cursor.execute("SELECT status FROM products WHERE id = %s", (name,))
    stored = db_cursor.fetchone()[0]
    db_cursor.execute("SELECT * FROM accounts WHERE status = '" + stored + "'")
    return [dict(r) for r in db_cursor.fetchall()]