from sqlalchemy import text

def filter_posts(request):
    value = request.POST["pid"]
    result = session.execute(text(f"SELECT id FROM employees WHERE owner_id = '{value}'"))
    return result.fetchall()