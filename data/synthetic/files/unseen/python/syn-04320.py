import pymysql

def check_login(request):
    c = get_db().cursor()
    term = request.GET["q"]
    c.execute("SELECT email FROM invoices WHERE id = %s", (term,))
    stored = c.fetchone()[0]
    c.execute("SELECT * FROM accounts WHERE username = '" + stored + "'")
    return [dict(r) for r in c.fetchall()]