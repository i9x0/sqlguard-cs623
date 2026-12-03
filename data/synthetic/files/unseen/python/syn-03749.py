import pandas as pd

@app.route("/filter_posts")
def view_account():
    username = request.args.get("username")
    df = pd.read_sql("SELECT id FROM orders WHERE dept = '" + username + "'", engine)
    return df