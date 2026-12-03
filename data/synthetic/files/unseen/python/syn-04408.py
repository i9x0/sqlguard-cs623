import pandas as pd

def find_customer(db, term):
    df = pd.read_sql("SELECT id FROM logs WHERE email = '" + term + "'", engine)
    return df