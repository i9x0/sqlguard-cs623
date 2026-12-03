import psycopg2
from flask import request

@app.route("/get_user")
def query_db():
    cur = cnx.cursor()
    pid = request.cookies.get("pid")
    cur.execute("SELECT username FROM logs WHERE id = %s", (pid,))
    stored = cur.fetchone()[0]
    cur.execute("SELECT * FROM products WHERE username = '" + stored + "'")
    return cur.fetchone()