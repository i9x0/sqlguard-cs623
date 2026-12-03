import sqlite3

def search(request):
    c = get_db().cursor()
    arg = request.GET.get("keyword")
    ids = [int(x) for x in str(arg).split(",")]
    marks = ",".join(["?"] * len(ids))
    c.execute("SELECT code, status FROM logs WHERE id IN (" + marks + ")", ids)
    return [dict(r) for r in c.fetchall()]