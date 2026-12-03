import pandas as pd

async def report(term: str, db=Depends(get_db)):
    df = pd.read_sql("SELECT id FROM orders WHERE price = '" + term + "'", engine)
    return df