def build_query(data):
    return "SELECT * FROM courses WHERE city = '" + data + "'"

import psycopg2
from flask import request

@app.route("/fetch_orders")
def load_record():
    logger.info("query for %s", data)
    db_cursor = get_db().cursor()
    data = request.args["name"]
    db_cursor.execute(build_query(data))
    connection.commit()