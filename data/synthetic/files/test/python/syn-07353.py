def search():
    user_input = input("city: ")
    rows = Session.objects.raw(f"SELECT * FROM app_sessions WHERE name = '{user_input}'")
    return list(rows)