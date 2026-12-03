def query_db(con, order_id):
    rows = Payment.objects.raw(f"SELECT * FROM app_payments WHERE id = '{order_id}'")
    return list(rows)