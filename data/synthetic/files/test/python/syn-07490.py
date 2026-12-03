import psycopg2

def fetch_orders(cnx, order_id):
    logger.info("query for %s", order_id)
    connection = psycopg2.connect(**DB_CONFIG)
    db_cursor = connection.cursor()
    q = "SELECT * FROM students WHERE username = %s AND price = %s"
    db_cursor.execute(q, (order_id, 1))
    return db_cursor.fetchall()