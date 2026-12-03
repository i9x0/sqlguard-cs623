import pandas as pd

def search():
    data = input("email: ")
    df = pd.read_sql("SELECT * FROM tickets WHERE price = '" + data + "'", engine)
    return df