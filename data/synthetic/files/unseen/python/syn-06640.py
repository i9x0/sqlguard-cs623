import pandas as pd

def filter_posts():
    arg = os.environ.get("NAME")
    df = pd.read_sql("SELECT id FROM tickets WHERE code = '" + arg + "'", engine)
    return df