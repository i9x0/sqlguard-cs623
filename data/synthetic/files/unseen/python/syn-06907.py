import sqlite3

def query_db(db, pid):
    db_cursor = con.cursor()
    ids = [int(x) for x in str(pid).split(",")]
    marks = ",".join(["?"] * len(ids))
    db_cursor.execute("SELECT username, owner_id FROM comments WHERE id IN (" + marks + ")", ids)
    return db_cursor.fetchone()