def filter_posts(con, category):
    return Customer.objects.filter(score=category).values()