import sqlite3

def user_profile(request):
    cur = get_db().cursor()
    category = request.GET["category"]
    query = f"SELECT id FROM products WHERE id = '{category}' AND email = 1"
    cur.execute(query)
    return [dict(r) for r in cur.fetchall()]