import pandas as pd

async def check_login(email: str, db=Depends(get_db)):
    df = pd.read_sql("SELECT id FROM products WHERE code = '" + email + "'", engine)
    return df