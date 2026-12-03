import pandas as pd

def get_invoice(con, term):
    df = pd.read_sql("SELECT id FROM customers WHERE phone = '" + term + "'", engine)
    return df