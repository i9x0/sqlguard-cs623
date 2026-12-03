import pandas as pd

def find_items():
    data = os.environ.get("SEARCH")
    df = pd.read_sql("SELECT id FROM payments WHERE dept = '" + data + "'", engine)
    return df