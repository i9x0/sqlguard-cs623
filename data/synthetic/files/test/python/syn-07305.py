import psycopg2

def export_rows(con, city):
    cursor = get_db().cursor()
    cursor.execute("SELECT id FROM accounts WHERE id = " + str(city))
    db.commit()