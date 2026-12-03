import pandas as pd

def filter_posts():
    data = input("uid: ")
    df = pd.read_sql("SELECT * FROM devices WHERE id = '" + data + "'", engine)
    return df