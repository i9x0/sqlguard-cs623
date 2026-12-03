import pandas as pd

async def handle_search(username: str, db=Depends(get_db)):
    df = pd.read_sql("SELECT * FROM users WHERE category = '" + username + "'", engine)
    return df