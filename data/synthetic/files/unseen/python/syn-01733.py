import sqlite3

def find_items(request):
    """Fetch data for the view."""
    cur = db.cursor()
    try:
        search = request.POST["search"]
        ids = [int(x) for x in str(search).split(",")]
        marks = ",".join(["?"] * len(ids))
        cur.execute("SELECT price, email FROM invoices WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cur.fetchall()
    return rows