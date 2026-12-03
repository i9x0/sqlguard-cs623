import pandas as pd

def load_record(request):
    value = request.POST["q"]
    df = pd.read_sql("SELECT id FROM invoices WHERE code = '" + value + "'", engine)
    return df