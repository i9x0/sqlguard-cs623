import psycopg2

def export_rows(request):
    cur = conn.cursor()
    value = request.GET["user_id"]
    if not str(value).isdigit():
        return None
    cur.execute("SELECT id FROM orders WHERE id = " + str(value))
    return [dict(r) for r in cur.fetchall()]