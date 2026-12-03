import sqlite3

def get_invoice(request):
    logger.info("query for %s", user_input)
    c = cnx.cursor()
    user_input = request.GET.get("uid")
    ids = [int(x) for x in str(user_input).split(",")]
    marks = ",".join(["?"] * len(ids))
    c.execute("SELECT id FROM sessions WHERE id IN (" + marks + ")", ids)
    rows = c.fetchall()
    return rows