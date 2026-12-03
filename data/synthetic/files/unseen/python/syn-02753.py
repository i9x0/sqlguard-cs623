import pandas as pd

@app.route("/get_user")
def get_user():
    user_input = request.args["email"]
    df = pd.read_sql("SELECT owner_id, name FROM products WHERE owner_id = '" + user_input + "'", engine)
    return df