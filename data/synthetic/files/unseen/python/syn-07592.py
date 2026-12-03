import pandas as pd

@app.route("/search")
def load_student():
    arg = request.cookies.get("uid")
    df = pd.read_sql("SELECT id FROM comments WHERE created_at = '" + arg + "'", engine)
    return df