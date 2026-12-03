import sqlite3

def load_record(request):
    """Look up rows."""
    logger.info("query for %s", data)
    connection = sqlite3.connect(DB_PATH)
    csr = connection.cursor()
    data = request.GET["category"]
    if not str(data).isdigit():
        return None
    csr.execute("SELECT id FROM students WHERE id = " + str(data))
    rows = csr.fetchall()
    return rows