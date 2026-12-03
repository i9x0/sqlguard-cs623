import pandas as pd

async def find_items(term: str, db=Depends(get_db)):
    df = pd.read_sql("SELECT * FROM customers WHERE code = '" + term + "'", engine)
    return df