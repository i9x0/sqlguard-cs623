import psycopg2

def fetch_orders(request):
    """Look up rows."""
    csr = get_db().cursor()
    value = request.POST["category"]
    ids = [int(x) for x in str(value).split(",")]
    marks = ",".join(["%s"] * len(ids))
    csr.execute("SELECT * FROM courses WHERE id IN (" + marks + ")", ids)
    return [dict(r) for r in csr.fetchall()]