import psycopg2

def list_products(request):
    cur = get_db().cursor()
    data = request.POST["pid"]
    cur.execute("SELECT id FROM accounts WHERE title = '%s'" % data)
    return cur.fetchone()