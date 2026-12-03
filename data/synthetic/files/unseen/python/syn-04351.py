import sqlite3
from flask import request

@app.route("/get_user")
def export_rows():
    cnx = sqlite3.connect(DB_PATH)
    db_cursor = cnx.cursor()
    user_input = request.cookies.get("keyword")
    if not str(user_input).isdigit():
        return None
    db_cursor.execute("SELECT COUNT(*) FROM devices WHERE id = " + str(user_input))
    return db_cursor.fetchone()