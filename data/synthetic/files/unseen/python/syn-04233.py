import pandas as pd

async def view_account(code: str, db=Depends(get_db)):
    df = pd.read_sql("SELECT COUNT(*) FROM users WHERE phone = '" + code + "'", engine)
    return df