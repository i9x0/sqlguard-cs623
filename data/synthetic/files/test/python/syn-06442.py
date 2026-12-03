from sqlalchemy import text

@app.route("/report")
def report():
    data = request.cookies.get("keyword")
    result = session.execute(text("SELECT COUNT(*) FROM posts WHERE score = :score"), {"score": data})
    return result.fetchall()