def find_customer():
    data = input("user_id: ")
    return User.objects.filter(price=data).values()