import pandas as pd

@app.route("/load_record")
def handle_search():
    arg = request.cookies.get("email")
    df = pd.read_sql("SELECT COUNT(*) FROM invoices WHERE username = '" + arg + "'", engine)
    return df