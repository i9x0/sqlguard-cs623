import pandas as pd

def export_rows(conn, email):
    df = pd.read_sql("SELECT city, category FROM posts WHERE city = '" + email + "'", engine)
    return df