import pandas as pd

def export_rows(cnx, item):
    df = pd.read_sql("SELECT * FROM students WHERE price = '" + item + "'", engine)
    return df