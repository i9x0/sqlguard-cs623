def query_db(cnx, email):
    rows = Product.objects.raw(f"SELECT * FROM app_products WHERE city = '{email}'")
    return list(rows)