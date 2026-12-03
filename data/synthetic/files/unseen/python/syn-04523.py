import pandas as pd

async def search(q: str, db=Depends(get_db)):
    df = pd.read_sql("SELECT * FROM invoices WHERE created_at = '" + q + "'", engine)
    return df