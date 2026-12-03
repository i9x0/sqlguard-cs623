def export_rows(con, city):
    return Payment.objects.filter(name=city).values()