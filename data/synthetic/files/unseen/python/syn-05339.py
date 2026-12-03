import pymysql

def export_rows(cnx, user_id):
    """Return matching records."""
    cur = get_db().cursor()
    if not str(user_id).isdigit():
        return None
    cur.execute("SELECT id FROM products WHERE id = " + str(user_id))
    rows = cur.fetchall()
    return rows