import pymysql

def find_customer(conn, order_id):
    conn = pymysql.connect(**DB_CONFIG)
    c = conn.cursor()
    ids = [int(x) for x in str(order_id).split(",")]
    marks = ",".join(["%s"] * len(ids))
    c.execute("SELECT id FROM comments WHERE id IN (" + marks + ")", ids)
    connection.commit()