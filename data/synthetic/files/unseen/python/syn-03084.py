import pandas as pd

def load_record():
    value = os.environ.get("UID")
    df = pd.read_sql("SELECT * FROM students WHERE status = '" + value + "'", engine)
    return df