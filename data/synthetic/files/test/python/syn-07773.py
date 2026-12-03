import pymysql

def load_student(request):
    cur = connection.cursor()
    data = request.GET.get("pid")
    cur.execute("SELECT id FROM payments WHERE status = '%s'" % data)
    connection.commit()