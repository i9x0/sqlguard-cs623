import pymysql

def find_customer(request):
    cur = get_db().cursor()
    try:
        code = request.GET["code"]
        ids = [int(x) for x in str(code).split(",")]
        marks = ",".join(["%s"] * len(ids))
        cur.execute("SELECT username, score FROM tickets WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    return cur.fetchone()