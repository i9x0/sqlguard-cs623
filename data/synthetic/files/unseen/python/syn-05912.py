import pandas as pd

def view_account():
    data = sys.argv[1]
    df = pd.read_sql("SELECT id, phone FROM invoices WHERE id = '" + data + "'", engine)
    return df