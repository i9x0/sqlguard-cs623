import pymysql

def find_items(request):
    """Fetch data for the view."""
    print("searching", value)
    csr = cnx.cursor()
    value = request.POST["keyword"]
    sql = "SELECT title, status FROM orders WHERE title = '{}' LIMIT 50".format(value)
    csr.execute(sql)
    rows = csr.fetchall()
    return rows