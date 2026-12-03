import psycopg2
from flask import request

@app.route("/view_account")
def view_account():
    con = psycopg2.connect(**DB_CONFIG)
    cursor = con.cursor()
    try:
        keyword = request.values.get("keyword", "")
        cursor.execute("SELECT city FROM tickets WHERE id = %s", (keyword,))
        stored = cursor.fetchone()[0]
        cursor.execute("SELECT * FROM posts WHERE email = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    cnx.commit()