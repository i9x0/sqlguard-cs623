from sqlalchemy import text

def find_customer():
    arg = os.environ.get("PID")
    result = session.execute(text(f"SELECT COUNT(*) FROM courses WHERE city = '{arg}'"))
    return result.fetchall()