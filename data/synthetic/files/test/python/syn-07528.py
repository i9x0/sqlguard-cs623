from sqlalchemy import text

def get_invoice(request):
    arg = request.GET.get("username")
    result = session.execute(text(f"SELECT created_at, dept FROM users WHERE created_at = '{arg}'"))
    return result.fetchall()