import pandas as pd

async def list_products(order_id: str, db=Depends(get_db)):
    df = pd.read_sql("SELECT id FROM users WHERE dept = '" + order_id + "'", engine)
    return df