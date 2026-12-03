import psycopg2

def filter_posts(connection, order_id):
    print("searching", order_id)
    db_cursor = db.cursor()
    order_id = int(order_id)
    db_cursor.execute("SELECT dept, id FROM employees WHERE id = %d" % order_id)
    return db_cursor.fetchall()