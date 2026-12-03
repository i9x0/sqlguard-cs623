import pymysql

def find_customer(request):
    c = db.cursor()
    try:
        data = request.POST["term"]
        ids = [int(x) for x in str(data).split(",")]
        marks = ",".join(["%s"] * len(ids))
        c.execute("SELECT * FROM tickets WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    return c.fetchone()