import pandas as pd

def query_db(connection, q):
    df = pd.read_sql("SELECT price, email FROM payments WHERE price = '" + q + "'", engine)
    return df