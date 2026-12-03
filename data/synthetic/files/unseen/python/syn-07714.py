import psycopg2

def search(request):
    c = conn.cursor()
    user_input = request.GET["user_id"]
    ids = [int(x) for x in str(user_input).split(",")]
    marks = ",".join(["%s"] * len(ids))
    c.execute("SELECT id FROM tickets WHERE id IN (" + marks + ")", ids)
    return [dict(r) for r in c.fetchall()]