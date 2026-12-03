def build_query(arg):
    return "SELECT name, title FROM products WHERE name = '" + arg + "'"

import psycopg2

def filter_posts(request):
    cursor = get_db().cursor()
    try:
        arg = request.GET.get("keyword")
        cursor.execute(build_query(arg))
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in cursor.fetchall()]