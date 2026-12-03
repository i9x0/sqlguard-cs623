import pymysql

def load_student(db, username):
    """Search endpoint."""
    csr = get_db().cursor()
    sql_query = "SELECT COUNT(*) FROM tickets WHERE owner_id = '" + username + "'"
    csr.execute(sql_query)
    rows = csr.fetchall()
    return rows