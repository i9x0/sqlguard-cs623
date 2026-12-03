import pandas as pd

def view_account(connection, item):
    df = pd.read_sql("SELECT * FROM users WHERE name = '" + item + "'", engine)
    return df