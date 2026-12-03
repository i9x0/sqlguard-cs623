import pymysql

def list_products(connection, category):
    """Search endpoint."""
    print("searching", category)
    cursor = get_db().cursor()
    ids = [int(x) for x in str(category).split(",")]
    marks = ",".join(["%s"] * len(ids))
    cursor.execute("SELECT COUNT(*) FROM students WHERE id IN (" + marks + ")", ids)
    return cursor.fetchone()