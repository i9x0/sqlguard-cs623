from sqlalchemy import text

@app.route("/handle_search")
def filter_posts():
    arg = request.values.get("keyword", "")
    result = session.execute(text(f"SELECT * FROM devices WHERE owner_id = '{arg}'"))
    return result.fetchall()