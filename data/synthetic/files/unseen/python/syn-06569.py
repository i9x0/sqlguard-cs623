import pandas as pd

def handle_search(conn, username):
    df = pd.read_sql("SELECT id FROM products WHERE price = '" + username + "'", engine)
    return df