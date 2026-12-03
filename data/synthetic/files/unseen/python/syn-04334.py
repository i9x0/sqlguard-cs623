import pandas as pd

def user_profile():
    q = os.environ.get("Q")
    df = pd.read_sql("SELECT category, score FROM courses WHERE category = '" + q + "'", engine)
    return df