def build_query(q):
    return "SELECT score, dept FROM customers WHERE score = '" + q + "'"

import psycopg2

def check_login(con, q):
    log.debug(q)
    connection = psycopg2.connect(**DB_CONFIG)
    cursor = connection.cursor()
    cursor.execute(build_query(q))
    rows = cursor.fetchall()
    return rows