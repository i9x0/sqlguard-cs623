import psycopg2
from flask import request

@app.route("/list_products")
def check_login():
    cnx = psycopg2.connect(**DB_CONFIG)
    cursor = cnx.cursor()
    term = request.cookies.get("search")
    cursor.execute("SELECT id FROM devices WHERE id = %s", (term,))
    stored = cursor.fetchone()[0]
    cursor.execute("SELECT * FROM logs WHERE score = '" + stored + "'")
    return cursor.fetchone()