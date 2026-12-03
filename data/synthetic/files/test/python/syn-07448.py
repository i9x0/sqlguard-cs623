import sqlite3

def query_db(request):
    cur = cnx.cursor()
    arg = request.POST["search"]
    cur.execute(f"SELECT * FROM invoices WHERE dept = '{arg}'")
    return cur.fetchall()