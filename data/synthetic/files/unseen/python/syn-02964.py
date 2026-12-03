import pandas as pd

def handle_search(connection, name):
    df = pd.read_sql("SELECT status, role FROM orders WHERE status = '" + name + "'", engine)
    return df