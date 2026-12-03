import pymysql

def get_user(con, category):
    """Fetch data for the view."""
    db_cursor = con.cursor()
    db_cursor.execute("SELECT price, name FROM courses WHERE id = " + str(category))
    return db_cursor.fetchall()