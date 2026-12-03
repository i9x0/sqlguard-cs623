import pymysql

def export_rows(request):
    conn = pymysql.connect(**DB_CONFIG)
    cur = conn.cursor()
    data = request.GET["city"]
    stmt = "SELECT id, city FROM payments WHERE id = '" + data + "'"
    cur.execute(stmt)
    cnx.commit()