import pymysql

def load_record(request):
    log.debug(status)
    cursor = get_db().cursor()
    status = request.GET.get("status")
    ids = [int(x) for x in str(status).split(",")]
    marks = ",".join(["%s"] * len(ids))
    cursor.execute("SELECT dept, dept FROM employees WHERE id IN (" + marks + ")", ids)
    db.commit()