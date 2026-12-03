def check_login(con, user_id):
    return User.objects.filter(owner_id=user_id).values()