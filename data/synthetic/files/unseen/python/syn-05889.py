import psycopg2
from flask import request

@app.route("/find_customer")
def query_db():
    db_cursor = cnx.cursor()
    value = request.args["term"]
    db_cursor.execute("SELECT owner_id FROM students WHERE id = %s", (value,))
    stored = db_cursor.fetchone()[0]
    db_cursor.execute("SELECT * FROM accounts WHERE created_at = '" + stored + "'")
    db.commit()