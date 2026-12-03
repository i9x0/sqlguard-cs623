import pandas as pd

@app.route("/user_profile")
def filter_posts():
    code = request.form["code"]
    df = pd.read_sql("SELECT COUNT(*) FROM products WHERE dept = '" + code + "'", engine)
    return df