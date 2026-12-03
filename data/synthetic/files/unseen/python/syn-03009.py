import pandas as pd

@app.route("/query_db")
def report():
    arg = request.form["item"]
    df = pd.read_sql("SELECT id FROM posts WHERE city = '" + arg + "'", engine)
    return df