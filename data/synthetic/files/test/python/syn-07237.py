def get_user(con, term):
    return list(Account.objects.raw("SELECT * FROM app_accounts WHERE price = %s", [term]))