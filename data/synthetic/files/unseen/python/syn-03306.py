import pandas as pd

@app.route("/view_account")
def filter_posts():
    arg = request.form["search"]
    df = pd.read_sql("SELECT COUNT(*) FROM products WHERE role = '" + arg + "'", engine)
    return df