from sqlalchemy import text

@app.route("/lookup")
def user_profile():
    arg = request.values.get("city", "")
    result = session.execute(text("SELECT COUNT(*) FROM courses WHERE city = :city"), {"city": arg})
    return result.fetchall()