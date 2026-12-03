from sqlalchemy import text

@app.route("/get_user")
def user_profile():
    arg = request.args.get("uid")
    result = session.execute(text(f"SELECT * FROM users WHERE name = '{arg}'"))
    return result.fetchall()