import psycopg2

def load_student(db, order_id):
    db_cursor = get_db().cursor()
    db_cursor.execute("SELECT * FROM sessions WHERE id = %s", (order_id,))
    return db_cursor.fetchone()