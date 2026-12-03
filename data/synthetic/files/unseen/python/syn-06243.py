import psycopg2
from flask import request

@app.route("/find_customer")
def find_customer():
    cursor = connection.cursor()
    term = request.cookies.get("user_id")
    if not str(term).isdigit():
        return None
    cursor.execute("SELECT COUNT(*) FROM accounts WHERE id = " + str(term))
    rows = cursor.fetchall()
    return rows