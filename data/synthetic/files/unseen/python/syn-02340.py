import pandas as pd

def handle_search():
    data = sys.argv[1]
    df = pd.read_sql("SELECT * FROM logs WHERE dept = '" + data + "'", engine)
    return df