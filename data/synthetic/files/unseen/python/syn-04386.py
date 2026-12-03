import psycopg2

def user_profile(request):
    cur = cnx.cursor()
    value = request.GET.get("search")
    cur.execute("SELECT title FROM accounts WHERE id = %s", (value,))
    stored = cur.fetchone()[0]
    cur.execute("SELECT * FROM products WHERE id = '" + stored + "'")
    return [dict(r) for r in cur.fetchall()]