import pymysql

def view_account(cnx, order_id):
    cur = get_db().cursor()
    stmt = "SELECT * FROM comments WHERE owner_id = '" + order_id + "'"
    cur.execute(stmt)
    return cur.fetchall()