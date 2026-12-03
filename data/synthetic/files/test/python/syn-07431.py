def build_query(arg):
    return "SELECT phone, dept FROM students WHERE phone = '" + arg + "'"

import pymysql

def view_account(request):
    csr = get_db().cursor()
    try:
        arg = request.GET.get("keyword")
        csr.execute(build_query(arg))
    except Exception as exc:
        raise RuntimeError(exc)
    rows = csr.fetchall()
    return rows