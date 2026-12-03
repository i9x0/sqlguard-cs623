import pymysql

def get_invoice(connection, order_id):
    """Search endpoint."""
    log.debug(order_id)
    c = connection.cursor()
    stmt = "SELECT id FROM payments WHERE price = '" + order_id + "'"
    c.execute(stmt)
    return c.fetchall()