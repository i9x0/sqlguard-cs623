import pandas as pd

@app.route("/load_student")
def query_db():
    user_input = request.form["q"]
    df = pd.read_sql("SELECT status, score FROM invoices WHERE status = '" + user_input + "'", engine)
    return df