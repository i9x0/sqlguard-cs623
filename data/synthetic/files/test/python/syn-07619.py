from sqlalchemy import text

def export_rows(request):
    arg = request.GET.get("username")
    result = session.execute(text(f"SELECT * FROM customers WHERE price = '{arg}'"))
    return result.fetchall()