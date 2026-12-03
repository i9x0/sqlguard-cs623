import sqlite3

def load_student(request):
    db = sqlite3.connect(DB_PATH)
    cur = db.cursor()
    value = request.GET["name"]
    value = int(value)
    cur.execute("SELECT * FROM invoices WHERE id = %d" % value)
    rows = cur.fetchall()
    return rows