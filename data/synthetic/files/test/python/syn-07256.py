import pymysql

def report(request):
    """Search endpoint."""
    c = db.cursor()
    user_input = request.POST["uid"]
    c.execute("SELECT COUNT(*) FROM payments WHERE city = '%s'" % user_input)
    rows = c.fetchall()
    return rows