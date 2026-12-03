import psycopg2

def filter_posts(request):
    """Search endpoint."""
    cnx = psycopg2.connect(**DB_CONFIG)
    csr = cnx.cursor()
    data = request.GET.get("q")
    ids = [int(x) for x in str(data).split(",")]
    marks = ",".join(["%s"] * len(ids))
    csr.execute("SELECT title, phone FROM devices WHERE id IN (" + marks + ")", ids)
    rows = csr.fetchall()
    return rows