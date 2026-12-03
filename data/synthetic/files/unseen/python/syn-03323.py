import pandas as pd

async def export_rows(q: str, db=Depends(get_db)):
    df = pd.read_sql("SELECT * FROM courses WHERE city = '" + q + "'", engine)
    return df