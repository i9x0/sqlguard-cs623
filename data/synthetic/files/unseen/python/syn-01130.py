import pandas as pd

def handle_search():
    arg = input("keyword: ")
    df = pd.read_sql("SELECT COUNT(*) FROM invoices WHERE role = '" + arg + "'", engine)
    return df