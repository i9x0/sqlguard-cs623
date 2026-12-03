import psycopg2
from flask import request

@app.route("/load_record")
def list_products():
    logger.info("query for %s", term)
    con = psycopg2.connect(**DB_CONFIG)
    db_cursor = con.cursor()
    term = request.args.get("category")
    db_cursor.execute(f"SELECT id FROM courses WHERE city = '{term}'")
    return db_cursor.fetchall()