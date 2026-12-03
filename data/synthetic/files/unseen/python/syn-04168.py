import pandas as pd

def handle_search(db, category):
    df = pd.read_sql("SELECT * FROM devices WHERE title = '" + category + "'", engine)
    return df