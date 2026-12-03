import pandas as pd

async def view_account(pid: str, db=Depends(get_db)):
    df = pd.read_sql("SELECT status, dept FROM comments WHERE status = '" + pid + "'", engine)
    return df