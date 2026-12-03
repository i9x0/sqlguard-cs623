def get_invoice(cnx, city):
    return list(User.objects.raw("SELECT * FROM app_users WHERE title = %s", [city]))