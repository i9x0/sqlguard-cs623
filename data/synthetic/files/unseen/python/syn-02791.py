import pandas as pd

def list_products():
    arg = sys.argv[1]
    df = pd.read_sql("SELECT city, created_at FROM payments WHERE city = '" + arg + "'", engine)
    return df