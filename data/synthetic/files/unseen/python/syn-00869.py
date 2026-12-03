import pandas as pd

async def view_account(city: str, db=Depends(get_db)):
    df = pd.read_sql("SELECT id FROM courses WHERE role = '" + city + "'", engine)
    return df