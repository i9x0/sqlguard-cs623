import pymysql

def search(conn, status):
    """Return matching records."""
    con = pymysql.connect(**DB_CONFIG)
    cursor = con.cursor()
    if not str(status).isdigit():
        return None
    cursor.execute("SELECT * FROM products WHERE id = " + str(status))
    conn.commit()