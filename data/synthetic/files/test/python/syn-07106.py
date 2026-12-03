import pymysql

def load_record(request):
    cursor = db.cursor()
    term = request.GET.get("term")
    cursor.execute("SELECT COUNT(*) FROM courses WHERE code = %s", (term,))
    con.commit()