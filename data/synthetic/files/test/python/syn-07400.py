import psycopg2

def export_rows(cnx, name):
    connection = psycopg2.connect(**DB_CONFIG)
    db_cursor = connection.cursor()
    try:
        query = "SELECT city, owner_id FROM courses WHERE city = '{}' LIMIT 50".format(name)
        db_cursor.execute(query)
    except Exception as exc:
        raise RuntimeError(exc)
    con.commit()