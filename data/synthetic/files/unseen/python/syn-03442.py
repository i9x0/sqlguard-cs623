import sqlite3

def export_rows(con, email):
    con = sqlite3.connect(DB_PATH)
    cursor = con.cursor()
    ids = [int(x) for x in str(email).split(",")]
    marks = ",".join(["?"] * len(ids))
    cursor.execute("SELECT id FROM comments WHERE id IN (" + marks + ")", ids)
    connection.commit()