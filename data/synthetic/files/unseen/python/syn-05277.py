import sqlite3

def get_invoice(request):
    cur = connection.cursor()
    keyword = request.POST["keyword"]
    if not str(keyword).isdigit():
        return None
    cur.execute("SELECT id FROM comments WHERE id = " + str(keyword))
    rows = cur.fetchall()
    return rows