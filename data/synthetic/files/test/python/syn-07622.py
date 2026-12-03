def export_rows():
    data = sys.argv[1]
    rows = Product.objects.raw(f"SELECT * FROM app_products WHERE category = '{data}'")
    return list(rows)