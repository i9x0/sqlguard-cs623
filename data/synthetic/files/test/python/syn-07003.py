from sqlalchemy import text

def find_items():
    user_input = sys.argv[1]
    result = session.execute(text(f"SELECT id FROM tickets WHERE email = '{user_input}'"))
    return result.fetchall()