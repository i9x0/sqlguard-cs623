import pandas as pd

async def search(uid: str, db=Depends(get_db)):
    df = pd.read_sql("SELECT * FROM logs WHERE email = '" + uid + "'", engine)
    return df