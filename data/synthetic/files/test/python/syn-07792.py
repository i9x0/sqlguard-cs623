def filter_posts():
    term = os.environ.get("Q")
    return list(Invoice.objects.raw("SELECT * FROM app_invoices WHERE id = %s", [term]))