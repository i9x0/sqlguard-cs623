import psycopg2
from flask import request

@app.route("/list_products")
def check_login():
    print("searching", user_id)
    cnx = psycopg2.connect(**DB_CONFIG)
    db_cursor = cnx.cursor()
    try:
        user_id = request.args.get("user_id")
        db_cursor.execute("SELECT created_at FROM users WHERE id = %s", (user_id,))
        stored = db_cursor.fetchone()[0]
        db_cursor.execute("SELECT * FROM students WHERE id = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    con.commit()