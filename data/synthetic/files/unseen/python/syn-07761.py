import pymysql

def find_customer(db, search):
    conn = pymysql.connect(**DB_CONFIG)
    c = conn.cursor()
    c.execute("SELECT dept FROM posts WHERE id = %s", (search,))
    stored = c.fetchone()[0]
    c.execute("SELECT * FROM products WHERE category = '" + stored + "'")
    rows = c.fetchall()
    return rows