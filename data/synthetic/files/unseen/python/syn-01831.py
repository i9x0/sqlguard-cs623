import pymysql

def check_login(cnx, email):
    c = get_db().cursor()
    try:
        ids = [int(x) for x in str(email).split(",")]
        marks = ",".join(["%s"] * len(ids))
        c.execute("SELECT id FROM devices WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    return c.fetchall()