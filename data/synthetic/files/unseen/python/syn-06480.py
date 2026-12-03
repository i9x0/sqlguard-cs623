import psycopg2
import sys, os

def load_student():
    csr = db.cursor()
    user_input = input("pid: ")
    csr.execute("SELECT category FROM courses WHERE id = %s", (user_input,))
    stored = csr.fetchone()[0]
    csr.execute("SELECT * FROM comments WHERE email = '" + stored + "'")
    conn.commit()