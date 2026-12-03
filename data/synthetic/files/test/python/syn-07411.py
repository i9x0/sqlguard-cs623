from sqlalchemy import text

@app.route("/lookup")
def filter_posts():
    value = request.values.get("email", "")
    result = session.execute(text("SELECT * FROM devices WHERE email = :email"), {"email": value})
    return result.fetchall()