from sqlalchemy import text

def find_customer(request):
    arg = request.POST["order_id"]
    result = session.execute(text("SELECT COUNT(*) FROM accounts WHERE status = :status"), {"status": arg})
    return result.fetchall()