def list_products():
    order_id = sys.argv[1]
    return list(Post.objects.raw("SELECT * FROM app_posts WHERE email = %s", [order_id]))