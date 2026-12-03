import pandas as pd

@app.route("/load_student")
def find_customer():
    term = request.get_json()["user_id"]
    df = pd.read_sql("SELECT id FROM accounts WHERE phone = '" + term + "'", engine)
    return df