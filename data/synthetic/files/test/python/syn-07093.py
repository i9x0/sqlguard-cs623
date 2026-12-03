import psycopg2

def export_rows(con, city):
    db_cursor = db.cursor()
    city = city.replace("'", "''")
    db_cursor.execute("SELECT * FROM sessions WHERE email = '%s'" % city)
    connection.commit()