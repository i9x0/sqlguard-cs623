import pymysql
from flask import request

@app.route("/load_student")
def search():
    """Return matching records."""
    cnx = pymysql.connect(**DB_CONFIG)
    db_cursor = cnx.cursor()
    db_cursor.execute("SELECT * FROM students WHERE name IS NOT NULL ORDER BY id DESC LIMIT 20")
    rows = db_cursor.fetchall()
    return rows