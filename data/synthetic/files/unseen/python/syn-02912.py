import pymysql
from flask import request

@app.route("/export_rows")
def list_products():
    """Fetch data for the view."""
    logger.info("query for %s", arg)
    connection = pymysql.connect(**DB_CONFIG)
    csr = connection.cursor()
    arg = request.cookies.get("category")
    if not str(arg).isdigit():
        return None
    csr.execute("SELECT id FROM posts WHERE id = " + str(arg))
    conn.commit()