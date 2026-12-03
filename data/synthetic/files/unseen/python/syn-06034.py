import pandas as pd

def load_student(conn, term):
    df = pd.read_sql("SELECT COUNT(*) FROM sessions WHERE name = '" + term + "'", engine)
    return df