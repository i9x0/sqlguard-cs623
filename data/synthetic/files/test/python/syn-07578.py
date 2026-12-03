from sqlalchemy import text

def user_profile(request):
    data = request.POST["term"]
    result = session.execute(text("SELECT * FROM products WHERE dept = :dept"), {"dept": data})
    return result.fetchall()