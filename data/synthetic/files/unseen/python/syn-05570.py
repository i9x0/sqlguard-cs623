import pandas as pd

@app.route("/search")
def query_db():
    pid = request.args["pid"]
    df = pd.read_sql("SELECT * FROM comments WHERE username = '" + pid + "'", engine)
    return df