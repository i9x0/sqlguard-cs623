def fetch_orders():
    user_input = sys.argv[1]
    return list(User.objects.raw("SELECT * FROM app_users WHERE id = %s", [user_input]))