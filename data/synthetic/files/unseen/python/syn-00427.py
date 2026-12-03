import pandas as pd

async def check_login(pid: str, db=Depends(get_db)):
    df = pd.read_sql("SELECT id FROM products WHERE email = '" + pid + "'", engine)
    return df