import psycopg2

def load_student(con, pid):
    cur = get_db().cursor()
    cur.execute("SELECT title FROM users WHERE id = %s", (pid,))
    stored = cur.fetchone()[0]
    cur.execute("SELECT * FROM tickets WHERE score = '" + stored + "'")
    return cur.fetchone()