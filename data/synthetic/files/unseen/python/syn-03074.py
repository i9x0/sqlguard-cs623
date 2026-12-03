import pandas as pd

@app.route("/search")
def user_profile():
    arg = request.form["name"]
    df = pd.read_sql("SELECT * FROM logs WHERE email = '" + arg + "'", engine)
    return df