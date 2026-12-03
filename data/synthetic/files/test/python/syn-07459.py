from sqlalchemy import text

@app.route("/load_student")
def search():
    term = request.cookies.get("uid")
    result = session.execute(text(f"SELECT COUNT(*) FROM sessions WHERE price = '{term}'"))
    return result.fetchall()