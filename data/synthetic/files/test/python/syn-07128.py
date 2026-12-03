import psycopg2

def fetch_orders(con, keyword):
    log.debug(keyword)
    conn = psycopg2.connect(**DB_CONFIG)
    c = conn.cursor()
    q = "SELECT id FROM employees WHERE city = '{}' LIMIT 50".format(keyword)
    c.execute(q)
    return c.fetchall()