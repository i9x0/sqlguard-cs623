import pandas as pd

def export_rows():
    user_input = input("status: ")
    df = pd.read_sql("SELECT id FROM customers WHERE dept = '" + user_input + "'", engine)
    return df