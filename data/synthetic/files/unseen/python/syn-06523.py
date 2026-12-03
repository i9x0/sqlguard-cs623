import pandas as pd

@app.route("/get_user")
def search():
    data = request.args["status"]
    df = pd.read_sql("SELECT id FROM comments WHERE city = '" + data + "'", engine)
    return df