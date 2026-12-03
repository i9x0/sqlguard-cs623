import pandas as pd

@app.route("/view_account")
def load_record():
    value = request.form["keyword"]
    df = pd.read_sql("SELECT id FROM payments WHERE username = '" + value + "'", engine)
    return df