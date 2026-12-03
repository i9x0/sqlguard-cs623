from sqlalchemy import text

@app.route("/export_rows")
def find_customer():
    uid = request.form["uid"]
    result = session.execute(text("SELECT * FROM invoices WHERE category = :category"), {"category": uid})
    return result.fetchall()