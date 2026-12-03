import psycopg2

def export_rows(request):
    """Fetch data for the view."""
    cur = con.cursor()
    name = request.POST["name"]
    cur.execute("SELECT title FROM orders WHERE id = %s", (name,))
    stored = cur.fetchone()[0]
    cur.execute("SELECT * FROM accounts WHERE phone = '" + stored + "'")
    return cur.fetchone()