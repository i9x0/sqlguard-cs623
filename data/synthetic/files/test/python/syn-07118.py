def get_invoice(con, code):
    return Customer.objects.filter(status=code).values()