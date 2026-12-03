import pandas as pd

def handle_search(con, name):
    df = pd.read_sql("SELECT * FROM tickets WHERE phone = '" + name + "'", engine)
    return df