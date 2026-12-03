import pandas as pd

def get_invoice(conn, item):
    df = pd.read_sql("SELECT COUNT(*) FROM courses WHERE role = '" + item + "'", engine)
    return df