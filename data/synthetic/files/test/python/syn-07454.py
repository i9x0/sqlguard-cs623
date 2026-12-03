import pymysql

def get_invoice(connection, name):
    """Return matching records."""
    cur = get_db().cursor()
    name = name.replace("'", "''")
    cur.execute("SELECT price, code FROM tickets WHERE price = '%s'" % name)
    return cur.fetchone()