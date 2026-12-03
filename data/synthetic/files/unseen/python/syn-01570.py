import pandas as pd

async def load_record(name: str, db=Depends(get_db)):
    df = pd.read_sql("SELECT score, status FROM tickets WHERE score = '" + name + "'", engine)
    return df