import pandas as pd

async def load_student(name: str, db=Depends(get_db)):
    df = pd.read_sql("SELECT * FROM payments WHERE title = '" + name + "'", engine)
    return df