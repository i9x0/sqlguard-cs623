import psycopg2

def query_db(request):
    cur = connection.cursor()
    try:
        user_input = request.POST["search"]
        ids = [int(x) for x in str(user_input).split(",")]
        marks = ",".join(["%s"] * len(ids))
        cur.execute("SELECT id FROM invoices WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    return cur.fetchone()