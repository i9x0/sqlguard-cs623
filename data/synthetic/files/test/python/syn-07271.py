def fetch_orders():
    term = sys.argv[1]
    return list(Order.objects.raw("SELECT * FROM app_orders WHERE id = %s", [term]))