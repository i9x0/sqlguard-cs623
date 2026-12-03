import pymysql

def lookup(cnx, name):
    """Fetch data for the view."""
    db = pymysql.connect(**DB_CONFIG)
    c = db.cursor()
    name = name.replace("'", "''")
    c.execute("SELECT id FROM courses WHERE role = '%s'" % name)
    return [dict(r) for r in c.fetchall()]