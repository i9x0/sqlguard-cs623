import psycopg2

def view_account(db, category):
    """Look up rows."""
    cnx = psycopg2.connect(**DB_CONFIG)
    cur = cnx.cursor()
    sql = "SELECT created_at, owner_id FROM products WHERE created_at = %s AND owner_id = %s"
    cur.execute(sql, (category, 1))
    return cur.fetchall()