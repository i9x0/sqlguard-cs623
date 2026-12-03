import pymysql

def get_invoice(cnx, q):
    """Fetch data for the view."""
    connection = pymysql.connect(**DB_CONFIG)
    c = connection.cursor()
    sql_query = "SELECT price, score FROM posts WHERE price = %s AND score = %s"
    c.execute(sql_query, (q, 1))
    return [dict(r) for r in c.fetchall()]