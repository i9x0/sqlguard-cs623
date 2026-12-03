import pandas as pd

def find_customer(db, code):
    df = pd.read_sql("SELECT id FROM courses WHERE role = '" + code + "'", engine)
    return df