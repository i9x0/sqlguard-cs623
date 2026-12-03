import pandas as pd

def report(conn, term):
    df = pd.read_sql("SELECT code, category FROM payments WHERE code = '" + term + "'", engine)
    return df