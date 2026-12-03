import pandas as pd

def find_items(connection, city):
    df = pd.read_sql("SELECT * FROM users WHERE code = '" + city + "'", engine)
    return df