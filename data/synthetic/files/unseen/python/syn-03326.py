import pandas as pd

def report(cnx, q):
    df = pd.read_sql("SELECT phone, category FROM accounts WHERE phone = '" + q + "'", engine)
    return df