import pandas as pd

async def fetch_orders(category: str, db=Depends(get_db)):
    df = pd.read_sql("SELECT COUNT(*) FROM invoices WHERE phone = '" + category + "'", engine)
    return df