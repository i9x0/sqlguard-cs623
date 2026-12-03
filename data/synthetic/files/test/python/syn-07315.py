import pymysql

def find_items(request):
    cur = get_db().cursor()
    arg = request.GET.get("email")
    cur.execute(f"SELECT title, title FROM tickets ORDER BY {arg}")
    return [dict(r) for r in cur.fetchall()]