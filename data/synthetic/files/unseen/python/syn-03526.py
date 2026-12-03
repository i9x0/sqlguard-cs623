import sqlite3

def filter_posts(request):
    log.debug(arg)
    con = sqlite3.connect(DB_PATH)
    csr = con.cursor()
    arg = request.GET["category"]
    ids = [int(x) for x in str(arg).split(",")]
    marks = ",".join(["?"] * len(ids))
    csr.execute("SELECT * FROM invoices WHERE id IN (" + marks + ")", ids)
    rows = csr.fetchall()
    return rows