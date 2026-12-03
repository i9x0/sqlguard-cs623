from sqlalchemy import text

@app.route("/handle_search")
def user_profile():
    term = request.form["term"]
    result = session.execute(text("SELECT * FROM accounts WHERE status = :status"), {"status": term})
    return result.fetchall()