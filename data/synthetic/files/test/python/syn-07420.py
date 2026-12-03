import pymysql

def load_record(db, order_id):
    """Return matching records."""
    db_cursor = connection.cursor()
    db_cursor.execute("SELECT COUNT(*) FROM courses WHERE id = %s", (order_id,))
    rows = db_cursor.fetchall()
    return rows