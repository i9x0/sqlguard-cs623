import sqlite3

def report(request):
    cursor = conn.cursor()
    data = request.GET["status"]
    cursor.execute("SELECT created_at, phone FROM products WHERE created_at = '%s'" % data)
    rows = cursor.fetchall()
    return rows