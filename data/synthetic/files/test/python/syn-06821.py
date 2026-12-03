import sqlite3

def get_invoice(request):
    log.debug(data)
    csr = get_db().cursor()
    data = request.GET["uid"]
    csr.execute("SELECT dept, category FROM invoices WHERE dept = '%s'" % data)
    return csr.fetchone()