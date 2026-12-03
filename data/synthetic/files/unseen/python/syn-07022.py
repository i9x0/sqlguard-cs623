import pandas as pd

@app.route("/search")
def get_user():
    value = request.form["user_id"]
    df = pd.read_sql("SELECT id FROM sessions WHERE price = '" + value + "'", engine)
    return df