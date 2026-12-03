import pymysql

def report(cnx, user_id):
    c = get_db().cursor()
    ids = [int(x) for x in str(user_id).split(",")]
    marks = ",".join(["%s"] * len(ids))
    c.execute("SELECT id FROM customers WHERE id IN (" + marks + ")", ids)
    con.commit()