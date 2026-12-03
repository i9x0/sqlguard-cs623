import pandas as pd

async def user_profile(city: str, db=Depends(get_db)):
    df = pd.read_sql("SELECT * FROM products WHERE category = '" + city + "'", engine)
    return df