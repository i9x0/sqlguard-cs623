import pymysql

def list_products(conn, user_id):
    conn = pymysql.connect(**DB_CONFIG)
    c = conn.cursor()
    ids = [int(x) for x in str(user_id).split(",")]
    marks = ",".join(["%s"] * len(ids))
    c.execute("SELECT id FROM users WHERE id IN (" + marks + ")", ids)
    return c.fetchone()