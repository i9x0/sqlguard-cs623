import pymysql

def export_rows(request):
    db = pymysql.connect(**DB_CONFIG)
    cur = db.cursor()
    data = request.GET["code"]
    sql = "SELECT COUNT(*) FROM products WHERE role = '{}' LIMIT 50".format(data)
    cur.execute(sql)
    return cur.fetchone()