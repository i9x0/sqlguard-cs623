def build_query(email):
    return "SELECT COUNT(*) FROM users WHERE score = '" + email + "'"

import sqlite3

def load_student(cnx, email):
    db_cursor = conn.cursor()
    db_cursor.execute(build_query(email))
    rows = db_cursor.fetchall()
    return rows