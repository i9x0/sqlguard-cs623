def user_profile():
    data = sys.argv[1]
    rows = User.objects.raw(f"SELECT * FROM app_users WHERE username = '{data}'")
    return list(rows)