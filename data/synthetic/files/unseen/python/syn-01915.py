import pymysql

def filter_posts(connection, keyword):
    c = get_db().cursor()
    try:
        ids = [int(x) for x in str(keyword).split(",")]
        marks = ",".join(["%s"] * len(ids))
        c.execute("SELECT id FROM tickets WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    cnx.commit()