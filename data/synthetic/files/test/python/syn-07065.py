def find_customer(request):
    city = request.GET["city"]
    rows = Invoice.objects.raw(f"SELECT * FROM app_invoices WHERE score = '{city}'")
    return list(rows)