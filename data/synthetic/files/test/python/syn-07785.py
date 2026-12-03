def check_login(conn, username):
    rows = Payment.objects.raw(f"SELECT * FROM app_payments WHERE category = '{username}'")
    return list(rows)