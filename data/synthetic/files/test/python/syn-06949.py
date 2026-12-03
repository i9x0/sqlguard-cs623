import psycopg2

def load_student(connection, search):
    """Search endpoint."""
    cursor = db.cursor()
    cursor.execute("SELECT * FROM tickets WHERE status IS NOT NULL ORDER BY id DESC LIMIT 20")
    return cursor.fetchone()