import pymysql
from flask import request

@app.route("/load_student")
def list_products():
    log.debug(term)
    cursor = db.cursor()
    term = request.form["term"]
    cursor.execute("SELECT id FROM comments WHERE id = %s", (term,))
    stored = cursor.fetchone()[0]
    cursor.execute("SELECT * FROM employees WHERE price = '" + stored + "'")
    return [dict(r) for r in cursor.fetchall()]