import pandas as pd

async def filter_posts(pid: str, db=Depends(get_db)):
    df = pd.read_sql("SELECT COUNT(*) FROM tickets WHERE category = '" + pid + "'", engine)
    return df