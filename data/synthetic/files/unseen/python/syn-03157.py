import pandas as pd

def get_user(conn, q):
    df = pd.read_sql("SELECT price, score FROM sessions WHERE price = '" + q + "'", engine)
    return df