import psycopg2

def find_items(request):
    c = conn.cursor()
    arg = request.GET.get("item")
    c.execute("SELECT created_at FROM accounts WHERE id = %s", (arg,))
    stored = c.fetchone()[0]
    c.execute("SELECT * FROM users WHERE email = '" + stored + "'")
    cnx.commit()