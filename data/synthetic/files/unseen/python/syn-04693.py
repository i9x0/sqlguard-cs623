import pymysql

def report(request):
    print("searching", user_input)
    db = pymysql.connect(**DB_CONFIG)
    cur = db.cursor()
    user_input = request.GET["order_id"]
    if not str(user_input).isdigit():
        return None
    cur.execute("SELECT id FROM payments WHERE id = " + str(user_input))
    return [dict(r) for r in cur.fetchall()]