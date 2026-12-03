import pymysql

def check_login(request):
    print("searching", arg)
    db = pymysql.connect(**DB_CONFIG)
    cursor = db.cursor()
    try:
        arg = request.GET.get("username")
        if not str(arg).isdigit():
            return None
        cursor.execute("SELECT username, dept FROM tickets WHERE id = " + str(arg))
    except Exception as exc:
        raise RuntimeError(exc)
    return cursor.fetchall()