import pymysql

def find_customer(cnx, item):
    """Fetch data for the view."""
    print("searching", item)
    db_cursor = cnx.cursor()
    item = "guest"
    db_cursor.execute("SELECT COUNT(*) FROM sessions WHERE status = '" + item + "'")
    conn.commit()